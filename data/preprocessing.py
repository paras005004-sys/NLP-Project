import re
import string

def clean_text(text: str) -> str:
    """
    Basic text cleaning:
    - lowercase
    - remove punctuation
    - remove extra spaces
    """
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def prepare_data(texts, summaries):
    """
    Prepares encoder texts and decoder summaries.

    IMPORTANT:
    - summaries get <start> and <end> tokens
    """

    cleaned_texts = []
    cleaned_summaries = []

    for text, summary in zip(texts, summaries):
        text = clean_text(text)
        summary = clean_text(summary)

        # skip empty rows
        if len(text) == 0 or len(summary) == 0:
            continue

        # 👇 THIS IS THE KEY FIX
        summary = f"start {summary} end"

        cleaned_texts.append(text)
        cleaned_summaries.append(summary)

    return cleaned_texts, cleaned_summaries
