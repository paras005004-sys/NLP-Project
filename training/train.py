import os
import pandas as pd
import tensorflow as tf
import pickle
from keras.models import Model
from keras.optimizers import Adam
from keras.callbacks import EarlyStopping, ReduceLROnPlateau

from utils.constants import (
    RAW_DATA_PATH,
    VALIDATION_DATA_PATH,
    ENCODER_PATH,
    DECODER_PATH,
    TEXT_VOCAB_SIZE,
    SUMMARY_VOCAB_SIZE,
    MAX_TEXT_LEN,
    MAX_SUMMARY_LEN,
    MODEL_DIR
)

from data.preprocessing import prepare_data
from utils.tokenizer import TokenizerWrapper
from models.encoder import build_encoder
from models.decoder import build_decoder


def train():
    # Load dataset
    print("Loading datasets...")
    train_df = pd.read_csv(RAW_DATA_PATH).head(50000)
    val_df = pd.read_csv(VALIDATION_DATA_PATH).head(50000)
    
    # Drop NAs
    train_df = train_df[["Text", "Summary"]].dropna()
    val_df = val_df[["Text", "Summary"]].dropna()
    
    # Load texts
    train_texts = train_df["Text"].astype(str).tolist()
    train_summaries = train_df["Summary"].astype(str).tolist()
    
    val_texts = val_df["Text"].astype(str).tolist()
    val_summaries = val_df["Summary"].astype(str).tolist()

    # Preprocess
    print(f"Preprocessing {len(train_texts)} training samples and {len(val_texts)} validation samples...")
    train_texts, train_summaries = prepare_data(train_texts, train_summaries)
    val_texts, val_summaries = prepare_data(val_texts, val_summaries)

    # Tokenization
    text_tokenizer = TokenizerWrapper(
        vocab_size=TEXT_VOCAB_SIZE,
        max_length=MAX_TEXT_LEN
    )

    summary_tokenizer = TokenizerWrapper(
        vocab_size=SUMMARY_VOCAB_SIZE,
        max_length=MAX_SUMMARY_LEN
    )

    print("Fitting tokenizers on training data...")
    text_tokenizer.fit(train_texts)
    summary_tokenizer.fit(train_summaries)

    # Encode Training Data
    encoder_input_data = text_tokenizer.encode(train_texts)
    decoder_full = summary_tokenizer.encode(train_summaries)
    decoder_input_data = decoder_full[:, :-1]
    decoder_target_data = decoder_full[:, 1:]
    decoder_target_data = decoder_target_data[..., None]
    
    # Encode Validation Data
    val_encoder_input = text_tokenizer.encode(val_texts)
    val_decoder_full = summary_tokenizer.encode(val_summaries)
    val_decoder_input = val_decoder_full[:, :-1]
    val_decoder_target = val_decoder_full[:, 1:]
    val_decoder_target = val_decoder_target[..., None]

    # Build ATTENTION model
    encoder = build_encoder(TEXT_VOCAB_SIZE)
    encoder_inputs = encoder.input
    encoder_outputs, state_h, state_c = encoder.output

    decoder = build_decoder(SUMMARY_VOCAB_SIZE)
    decoder_inputs, _, _, _ = decoder.input

    decoder_outputs_all = decoder(
        [decoder_inputs, encoder_outputs, state_h, state_c]
    )
    
    # Decoder now returns [outputs, state_h, state_c], we only need outputs for training
    decoder_outputs = decoder_outputs_all[0]

    model = Model(
        [encoder_inputs, decoder_inputs],
        decoder_outputs
    )

    model.summary()
    # Compile
    model.compile(
        optimizer=Adam(learning_rate=1e-3),
        loss="sparse_categorical_crossentropy",
        jit_compile=True
    )
    # Train
    print("Starting training...")
    model.fit(
        [encoder_input_data, decoder_input_data],
        decoder_target_data,
        batch_size=16,
        epochs=10, # Reduced epochs since dataset is larger
        validation_data=(
            [val_encoder_input, val_decoder_input],
            val_decoder_target
        ),
        callbacks=[
            EarlyStopping(
                monitor="val_loss",
                patience=3,
                restore_best_weights=True
            ),
            ReduceLROnPlateau(
                monitor="val_loss",
                patience=2,
                factor=0.5
            )
        ]
    )
    # Save models
    os.makedirs(os.path.dirname(ENCODER_PATH), exist_ok=True)

    encoder.save(ENCODER_PATH)
    decoder.save(DECODER_PATH)
    # Save tokenizers
    os.makedirs(MODEL_DIR, exist_ok=True)

    with open(os.path.join(MODEL_DIR, "text_tokenizer.pkl"), "wb") as f:
        pickle.dump(text_tokenizer, f)

    with open(os.path.join(MODEL_DIR, "summary_tokenizer.pkl"), "wb") as f:
        pickle.dump(summary_tokenizer, f)

    print("Training complete. Encoder & Decoder saved.")


if __name__ == "__main__":
    train()
