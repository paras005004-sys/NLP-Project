import os
import pandas as pd
import tensorflow as tf
import pickle
from keras.models import Model
from keras.optimizers import Adam
from keras.callbacks import EarlyStopping, ReduceLROnPlateau

from utils.constants import (
    RAW_DATA_PATH,
    ENCODER_PATH,
    DECODER_PATH,
    TEXT_VOCAB_SIZE,
    SUMMARY_VOCAB_SIZE,
    MAX_TEXT_LEN,
    MAX_SUMMARY_LEN
)

from data.preprocessing import prepare_data
from utils.tokenizer import TokenizerWrapper
from models.encoder import build_encoder
from models.decoder import build_decoder


def train():
    # Load dataset
    df = pd.read_csv(RAW_DATA_PATH).head(25000)
    df = df[["Text", "Summary"]].dropna()

    texts = df["Text"].astype(str).tolist()
    summaries = df["Summary"].astype(str).tolist()
    # Preprocess
    texts, summaries = prepare_data(texts, summaries)

    # Tokenization
    text_tokenizer = TokenizerWrapper(
        vocab_size=TEXT_VOCAB_SIZE,
        max_length=MAX_TEXT_LEN
    )

    summary_tokenizer = TokenizerWrapper(
        vocab_size=SUMMARY_VOCAB_SIZE,
        max_length=MAX_SUMMARY_LEN
    )

    text_tokenizer.fit(texts)
    summary_tokenizer.fit(summaries)

    encoder_input_data = text_tokenizer.encode(texts)
    decoder_full = summary_tokenizer.encode(summaries)
    # Teacher Forcing
    decoder_input_data = decoder_full[:, :-1]
    decoder_target_data = decoder_full[:, 1:]
    decoder_target_data = decoder_target_data[..., None]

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
        loss="sparse_categorical_crossentropy"
    )
    # Train
    model.fit(
        [encoder_input_data, decoder_input_data],
        decoder_target_data,
        batch_size=32,
        epochs=20,
        validation_split=0.1,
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
    os.makedirs("models/saved", exist_ok=True)

    with open("models/saved/text_tokenizer.pkl", "wb") as f:
        pickle.dump(text_tokenizer, f)

    with open("models/saved/summary_tokenizer.pkl", "wb") as f:
        pickle.dump(summary_tokenizer, f)

    print("✅ Training complete. Encoder & Decoder saved.")


if __name__ == "__main__":
    train()
