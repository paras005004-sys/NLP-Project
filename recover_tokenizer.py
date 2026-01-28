"""
Recover corrupted tokenizer without retraining the model.
Refits the tokenizer on the dataset and saves it using the fixed TokenizerWrapper.
"""

import os
import pickle
import pandas as pd
import tensorflow as tf
from utils.constants import (
    RAW_DATA_PATH,
    TEXT_VOCAB_SIZE,
    MAX_TEXT_LEN,
    SUMMARY_VOCAB_SIZE,
    MAX_SUMMARY_LEN,
    MODEL_DIR
)
from utils.tokenizer import TokenizerWrapper
from data.preprocessing import prepare_data

def recover_tokenizers():
    print("🚑 Starting Tokenizer Recovery...")
    
    # 1. Load Data (same subset as training)
    print("Loading dataset...")
    df = pd.read_csv(RAW_DATA_PATH).head(50000)
    df = df[["Text", "Summary"]].dropna()
    
    texts = df["Text"].astype(str).tolist()
    summaries = df["Summary"].astype(str).tolist()
    
    # 2. Preprocess
    print("Preprocessing data...")
    texts, summaries = prepare_data(texts, summaries)
    
    # 3. Text Tokenizer (The corrupted one)
    print("Refitting Text Tokenizer (this is fast)...")
    text_tokenizer = TokenizerWrapper(
        vocab_size=TEXT_VOCAB_SIZE,
        max_length=MAX_TEXT_LEN
    )
    text_tokenizer.fit(texts)
    
    # 4. Save Text Tokenizer
    save_path = os.path.join(MODEL_DIR, "text_tokenizer.pkl")
    print(f"Saving new tokenizer to {save_path}...")
    
    # Ensure directory exists
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    with open(save_path, "wb") as f:
        pickle.dump(text_tokenizer, f)
        
    print("✅ Text Tokenizer recovered and saved successfully!")
    
    # Verify Summary Tokenizer (Optional, but good to check)
    summary_tokenizer_path = os.path.join(MODEL_DIR, "summary_tokenizer.pkl")
    if not os.path.exists(summary_tokenizer_path):
        print("⚠️ Summary tokenizer also missing, recreating...")
        summary_tokenizer = TokenizerWrapper(
            vocab_size=SUMMARY_VOCAB_SIZE,
            max_length=MAX_SUMMARY_LEN
        )
        summary_tokenizer.fit(summaries)
        with open(summary_tokenizer_path, "wb") as f:
            pickle.dump(summary_tokenizer, f)
        print("✅ Summary Tokenizer restored.")
    else:
        print("✅ Summary Tokenizer already exists and is safe.")

if __name__ == "__main__":
    recover_tokenizers()
