import pickle
import os

from evaluation.rouge_eval import compute_rouge
from data.preprocessing import clean_text
from inference.summarize import summarize
from utils.constants import MODEL_DIR


def load_tokenizers():
    """Load text and summary tokenizers from saved files."""
    text_tokenizer_path = os.path.join(MODEL_DIR, "text_tokenizer.pkl")
    summary_tokenizer_path = os.path.join(MODEL_DIR, "summary_tokenizer.pkl")
    
    with open(text_tokenizer_path, "rb") as f:
        text_tokenizer = pickle.load(f)

    with open(summary_tokenizer_path, "rb") as f:
        summary_tokenizer = pickle.load(f)
    
    return text_tokenizer, summary_tokenizer


def run_inference_test():
    """Run inference tests and compute ROUGE scores."""
    text_tokenizer, summary_tokenizer = load_tokenizers()
    
    sample_text = "My name is Samarth , I am 21 years old"

    # Preprocess (same as training)
    sample_text = clean_text(sample_text)

    # Encode text
    encoded_text = text_tokenizer.encode([sample_text])

    summary = summarize(encoded_text, summary_tokenizer)

    print("SUMMARY:", summary)

    references = []
    predictions = []

    sample_pairs = [
        (
            "The Indian Space Research Organisation launched a new satellite.",
            "isro launched a new satellite"
        ),
        (
            "These headphones have excellent sound quality and battery life.",
            "headphones with great sound and battery life"
        ),
    ]

    for text, gold_summary in sample_pairs:
        encoded = text_tokenizer.encode([clean_text(text)])
        pred_summary = summarize(encoded, summary_tokenizer)

        references.append(gold_summary)
        predictions.append(pred_summary)

    print("\nROUGE SCORES:")
    scores = compute_rouge(references, predictions)

    for k, v in scores.items():
        print(k, v)


if __name__ == "__main__":
    run_inference_test()