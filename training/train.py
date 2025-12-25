import os
import pandas as pd
from keras.optimizers import Adam
from keras.callbacks import EarlyStopping, ReduceLROnPlateau
from utils.constants import RAW_DATA_PATH, ENCODER_PATH, DECODER_PATH, SEQ2SEQ_PATH
from data.preprocessing import prepare_data
from utils.tokenizer import TokenizerWrapper
from models.encoder import build_encoder
from models.decoder import build_decoder
from models.seq2seq import build_seq2seq
from utils.constants import (
    TEXT_VOCAB_SIZE,
    SUMMARY_VOCAB_SIZE,
    MAX_TEXT_LEN,
    MAX_SUMMARY_LEN
)

def train():
    # ---------- Load dataset ----------
    df = pd.read_csv(RAW_DATA_PATH).head(5000)
    df = df[["Text", "Summary"]].dropna()

    texts = df["Text"].astype(str).tolist()
    summaries = df["Summary"].astype(str).tolist()


    # ---------- Preprocess ----------
    texts, summaries = prepare_data(texts, summaries)

    # ---------- Tokenization ----------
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

    encoder_input = text_tokenizer.encode(texts)
    decoder_full = summary_tokenizer.encode(summaries)

    decoder_input = decoder_full[:, :-1]
    decoder_target = decoder_full[:, 1:]
    decoder_target = decoder_target[..., None]

    # ---------- Build models ----------
    encoder = build_encoder(TEXT_VOCAB_SIZE)
    decoder = build_decoder(SUMMARY_VOCAB_SIZE)
    model = build_seq2seq(encoder, decoder)

    # ---------- Compile ----------
    model.compile(
        optimizer=Adam(),
        loss="sparse_categorical_crossentropy"
    )

    # ---------- Train ----------
    model.fit(
        [encoder_input, decoder_input],
        decoder_target,
        batch_size=64,
        epochs=20,
        validation_split=0.1,
        callbacks=[
            EarlyStopping(patience=3, restore_best_weights=True),
            ReduceLROnPlateau(patience=2, factor=0.5)
        ]
    )

    # ---------- Save models ----------
    os.makedirs("models/saved", exist_ok=True)
    encoder.save(ENCODER_PATH)
    decoder.save(DECODER_PATH)
    model.save(SEQ2SEQ_PATH)

    print("✅ Models saved successfully")

if __name__ == "__main__":
    train()
