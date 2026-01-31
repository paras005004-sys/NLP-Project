"""
Download XSum dataset from HuggingFace and save to CSV format.

XSum dataset contains ~226K BBC articles with one-sentence summaries.
This is a high-quality dataset for abstractive summarization.
"""

import os
import pandas as pd
from datasets import load_dataset
from tqdm import tqdm

def download_xsum():
    """Download XSum dataset and save to CSV format."""
    
    print("📥 Downloading XSum dataset from HuggingFace...")
    print("This may take a few minutes on first download.\n")
    
    # Load dataset (will cache after first download)
    dataset = load_dataset("EdinburghNLP/xsum")
    
    print(f"✅ Dataset loaded successfully!")
    print(f"   - Train samples: {len(dataset['train']):,}")
    print(f"   - Validation samples: {len(dataset['validation']):,}")
    print(f"   - Test samples: {len(dataset['test']):,}\n")
    
    # Convert to pandas DataFrames
    print("📊 Converting to CSV format...")
    
    train_df = pd.DataFrame({
        'Text': dataset['train']['document'],
        'Summary': dataset['train']['summary']
    })
    
    val_df = pd.DataFrame({
        'Text': dataset['validation']['document'],
        'Summary': dataset['validation']['summary']
    })
    
    test_df = pd.DataFrame({
        'Text': dataset['test']['document'],
        'Summary': dataset['test']['summary']
    })
    
    # Create processed directory if it doesn't exist
    os.makedirs('data/preprocessed', exist_ok=True)
    
    # Save to CSV
    train_df.to_csv('data/preprocessed/xsum_train.csv', index=False)
    val_df.to_csv('data/preprocessed/xsum_val.csv', index=False)
    test_df.to_csv('data/preprocessed/xsum_test.csv', index=False)
    
    print("💾 Saved datasets:")
    print(f"   ✓ data/preprocessed/xsum_train.csv ({len(train_df):,} samples)")
    print(f"   ✓ data/preprocessed/xsum_val.csv ({len(val_df):,} samples)")
    print(f"   ✓ data/preprocessed/xsum_test.csv ({len(test_df):,} samples)\n")
    
    # Show sample
    print("📝 Sample from dataset:")
    print("─" * 80)
    sample = train_df.iloc[0]
    print(f"Document (first 200 chars):\n{sample['Text'][:200]}...\n")
    print(f"Summary:\n{sample['Summary']}\n")
    print("─" * 80)
    
    # Statistics
    print("\n📈 Dataset Statistics:")
    print(f"   Average document length: {train_df['Text'].str.len().mean():.0f} characters")
    print(f"   Average summary length: {train_df['Summary'].str.len().mean():.0f} characters")
    print(f"   Avg words in document: {train_df['Text'].str.split().str.len().mean():.0f}")
    print(f"   Avg words in summary: {train_df['Summary'].str.split().str.len().mean():.0f}")
    
    print("\n✅ XSum dataset download complete!")
    return train_df, val_df, test_df


if __name__ == "__main__":
    download_xsum()
