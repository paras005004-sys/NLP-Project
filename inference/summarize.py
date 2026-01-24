import numpy as np
from keras.models import load_model

from utils.constants import (
    MAX_SUMMARY_LEN,
    ENCODER_PATH,
    DECODER_PATH
)

# words to penalize (your dataset bias)
BAD_WORDS = {"great", "product", "good", "nice"}

def summarize(input_seq, summary_tokenizer, beam_width=3):
    """
    Beam-search decoding for seq2seq WITHOUT <start>/<end> tokens
    Compatible with your trained encoder/decoder models
    """

    # load models
    encoder_model = load_model(ENCODER_PATH)
    decoder_model = load_model(DECODER_PATH)

    # encode input
    encoder_outputs, state_h, state_c = encoder_model.predict(input_seq, verbose=0)

    # vocabulary
    vocab = summary_tokenizer.get_vocab()
    index_word = dict(enumerate(vocab))
    word_index = {w: i for i, w in index_word.items()}

    # assume 0 is padding → start with empty sequence
    beams = [([], 0.0)]

    for step in range(MAX_SUMMARY_LEN):
        new_beams = []

        for seq, score in beams:
            if len(seq) == 0:
                target_seq = np.zeros((1, 1), dtype="int64")
            else:
                target_seq = np.array(seq).reshape(1, -1)

            # IMPORTANT: decoder expects 4 inputs
            output_tokens = decoder_model.predict(
                [target_seq, encoder_outputs, state_h, state_c],
                verbose=0
            )

            probs = output_tokens[0, -1]
            top_tokens = np.argsort(probs)[-beam_width:]

            for tok in top_tokens:
                prob = probs[tok]
                if prob <= 0:
                    continue

                word = index_word.get(tok, "")

                new_score = score + np.log(prob + 1e-9)

                # penalize boring words
                if word in BAD_WORDS:
                    new_score -= 2.0

                new_beams.append((seq + [tok], new_score))

        beams = sorted(
            new_beams,
            key=lambda x: x[1],
            reverse=True
        )[:beam_width]

    best_seq = beams[0][0]

    summary_words = [
        index_word.get(tok, "")
        for tok in best_seq
        if tok != 0
    ]

    return " ".join(summary_words)
