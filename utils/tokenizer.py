# utils/tokenizer.py

from keras.layers import TextVectorization

class TokenizerWrapper:
    def __init__(
        self,
        vocab_size=30000,
        max_length=120,
        standardize="lower_and_strip_punctuation",
    ):
        self.vectorizer = TextVectorization(
            max_tokens=vocab_size,
            output_mode="int",
            output_sequence_length=max_length,
            standardize=standardize,
        )

    def fit(self, texts):
        self.vectorizer.adapt(texts)

    def encode(self, texts):
        return self.vectorizer(texts)

    def get_vocab(self):
        return self.vectorizer.get_vocabulary()
