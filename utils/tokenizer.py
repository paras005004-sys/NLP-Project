# utils/tokenizer.py

from keras.layers import TextVectorization

class TokenizerWrapper:
    def __init__(
        self,
        vocab_size=30000,
        max_length=120,
        standardize="lower_and_strip_punctuation",
    ):
        # Save config for pickling
        self.vocab_size = vocab_size
        self.max_length = max_length
        self.standardize = standardize
        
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

    def __getstate__(self):
        """Custom pickling to avoid UnicodeEncodeError on Windows."""
        return {
            "vocab_size": self.vocab_size,
            "max_length": self.max_length,
            "standardize": self.standardize,
            "vocabulary": self.vectorizer.get_vocabulary(),
        }

    def __setstate__(self, state):
        """Restore from custom pickle - handles both old and new formats."""
        # Check if this is the new format (has 'vocabulary' key)
        if "vocabulary" in state:
            # New format with explicit vocabulary
            self.vocab_size = state["vocab_size"]
            self.max_length = state["max_length"]
            self.standardize = state["standardize"]
            
            self.vectorizer = TextVectorization(
                max_tokens=self.vocab_size,
                output_mode="int",
                output_sequence_length=self.max_length,
                standardize=self.standardize,
            )
            self.vectorizer.set_vocabulary(state["vocabulary"])
        elif "vectorizer" in state:
            # Old format - restore attributes directly
            self.__dict__.update(state)
        else:
            # Fallback for other old formats
            self.__dict__.update(state)
