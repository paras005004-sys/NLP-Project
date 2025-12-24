import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z ]", "", text)
    return text

def prepare_data(texts, summaries):
    clean_texts = [clean_text(t) for t in texts]
    clean_summaries = [f"<start> {clean_text(s)} <end>" for s in summaries]
    return clean_texts, clean_summaries
