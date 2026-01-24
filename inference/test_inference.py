import pickle

from evaluation.rouge_eval import compute_rouge


from data.preprocessing import clean_text
from inference.summarize import summarize


with open("models/saved/text_tokenizer.pkl", "rb") as f:
    text_tokenizer = pickle.load(f)

with open("models/saved/summary_tokenizer.pkl", "rb") as f:
    summary_tokenizer = pickle.load(f)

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
    encoded = text_tokenizer.encode([text])
    pred_summary = summarize(encoded, summary_tokenizer)

    references.append(gold_summary)
    predictions.append(pred_summary)

print("\nROUGE SCORES:")
scores = compute_rouge(references, predictions)

for k, v in scores.items():
    print(k, v)