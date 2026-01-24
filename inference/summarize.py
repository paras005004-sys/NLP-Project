import numpy as np
from keras.models import load_model

from utils.constants import (
    MAX_SUMMARY_LEN,
    ENCODER_PATH,
    DECODER_PATH
)

# Load trained models
encoder_model = load_model(ENCODER_PATH)
decoder_model = load_model(DECODER_PATH)


def build_token_maps(tokenizer):
    """
    Build word_index and index_word from TokenizerWrapper
    """
    vocab = tokenizer.get_vocab()
    word_index = {word: idx for idx, word in enumerate(vocab)}
    index_word = {idx: word for idx, word in enumerate(vocab)}
    return word_index, index_word


def summarize(text_seq, summary_tokenizer):
    """
    Generate summary for a single encoded text sequence
    """

    # Encode input text
    encoder_outputs, state_h, state_c = encoder_model.predict(
        text_seq, verbose=0
    )

    # Token maps
    word_index, index_word = build_token_maps(summary_tokenizer)

    start_token = word_index.get("start")
    end_token = word_index.get("end")

    if start_token is None or end_token is None:
        raise ValueError(" start or end token not found in tokenizer vocab")

    # Initial decoder input (<start>)
    target_seq = np.array([[start_token]])

    summary_tokens = []

    for _ in range(MAX_SUMMARY_LEN):

        # Decoder prediction
        output_tokens = decoder_model.predict(
            [target_seq, encoder_outputs, state_h, state_c],
            verbose=0
        )

        # temperature decoding
        probs = output_tokens[0, -1, :]

        # temperature sampling (reduces repetition)
        temperature = 0.8
        probs = np.log(probs + 1e-9) / temperature
        probs = np.exp(probs)
        probs = probs / np.sum(probs)

        sampled_token = np.random.choice(len(probs), p=probs)

        # stop if same word repeats too much
        if len(summary_tokens) > 3 and summary_tokens[-1] == index_word.get(sampled_token, ""):
            break

        # Stop condition
        if sampled_token == end_token:
            break

        word = index_word.get(sampled_token, "")
        if word not in ["<start>", "<end>", ""]:
            summary_tokens.append(word)

        # Update target sequence
        target_seq = np.array([[sampled_token]])

    return " ".join(summary_tokens)


def batch_summarize(text_seqs, summary_tokenizer):
    """
    Generate summaries for multiple encoded text sequences
    """
    summaries = []

    for seq in text_seqs:
        seq = np.expand_dims(seq, axis=0)
        summary = summarize(seq, summary_tokenizer)
        summaries.append(summary)

    return summaries
