import numpy as np
from keras.models import load_model

from utils.constants import (
    MAX_SUMMARY_LEN,
    ENCODER_PATH,
    DECODER_PATH,
    LATENT_DIM
)


def summarize(input_seq, summary_tokenizer, beam_width=4):
    encoder_model = load_model(ENCODER_PATH)
    decoder_model = load_model(DECODER_PATH)
    
    # Detect if decoder returns states (new) or just outputs (old)
    test_output = decoder_model.predict(
        [np.array([[0]]), np.zeros((1, 1, LATENT_DIM)), np.zeros((1, LATENT_DIM)), np.zeros((1, LATENT_DIM))],
        verbose=0
    )
    has_states = isinstance(test_output, list) and len(test_output) == 3

    encoder_outputs, state_h, state_c = encoder_model.predict(input_seq, verbose=0)

    vocab = summary_tokenizer.vectorizer.get_vocabulary()
    index_word = dict(enumerate(vocab))
    word_index = {w: i for i, w in index_word.items()}

    start_token = word_index.get("start")
    end_token = word_index.get("end")

    if start_token is None or end_token is None:
        raise ValueError("start/end token missing")

    BAD_WORDS = {"great", "good", "love", "yum", "nice", "product"}

    # beam = (tokens, log_prob, h, c, coverage)
    beams = [([start_token], 0.0, state_h, state_c, set())]

    for step in range(MAX_SUMMARY_LEN):
        new_beams = []

        for tokens, score, h, c, coverage in beams:
            if tokens[-1] == end_token:
                new_beams.append((tokens, score, h, c, coverage))
                continue

            target_seq = np.array([[tokens[-1]]])

            decoder_output = decoder_model.predict(
                [target_seq, encoder_outputs, h, c],
                verbose=0
            )
            
            # Handle both old (1 output) and new (3 outputs) architectures
            if has_states:
                output_tokens, new_h, new_c = decoder_output
            else:
                output_tokens = decoder_output
                new_h, new_c = h, c  # Keep old states for old models

            probs = output_tokens[0, -1, :].astype("float64")

            # repetition penalty (softened)
            for t in tokens:
                probs[t] *= 0.5

            # generic word penalty (softened)
            for w in BAD_WORDS:
                idx = word_index.get(w)
                if idx is not None:
                    probs[idx] *= 0.3

            # normalize
            probs /= probs.sum() + 1e-9

            top_indices = np.argsort(probs)[-beam_width:]

            for idx in top_indices:
                p = probs[idx]
                if p <= 0:
                    continue

                new_tokens = tokens + [idx]
                new_score = score + np.log(p + 1e-9)

                # --- coverage penalty (token-level) ---
                new_coverage = coverage.copy()
                if idx in new_coverage:
                    new_score -= 1.0  # strong repetition penalty
                new_coverage.add(idx)

                length_penalty = (len(new_tokens) ** 0.7)
                final_score = new_score / length_penalty

                new_beams.append(
                    (new_tokens, final_score, new_h, new_c, new_coverage)
                )

        beams = sorted(
            new_beams,
            key=lambda x: x[1],
            reverse=True
        )[:beam_width]

    best_tokens = beams[0][0]

    summary_words = [
        index_word.get(t, "")
        for t in best_tokens
        if t not in (start_token, end_token, 0)
    ]

    return " ".join(summary_words)
