import pickle

from data.preprocessing import clean_text
from inference.summarize import summarize

with open("models/saved/text_tokenizer.pkl", "rb") as f:
    text_tokenizer = pickle.load(f)

with open("models/saved/summary_tokenizer.pkl", "rb") as f:
    summary_tokenizer = pickle.load(f)

sample_text = "The Indian Space Research Organisation successfully launched a new satellite to improve communication and weather forecasting."

# Preprocess (same as training)
sample_text = clean_text(sample_text)

# Encode text
encoded_text = text_tokenizer.encode([sample_text])

summary = summarize(encoded_text, summary_tokenizer)

print("SUMMARY:", summary)