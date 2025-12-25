import numpy as np
from utils.constants import MAX_SUMMARY_LEN
from keras.models import load_model
from utils.constants import ENCODER_PATH, DECODER_PATH

encoder_model = load_model(ENCODER_PATH)
decoder_model = load_model(DECODER_PATH)

def summarize(
    text_seq,
    encoder_model,
    decoder_model,
    summary_tokenizer
):
    state_h, state_c = encoder_model.predict(text_seq)

    start_token = summary_tokenizer.word_index["<start>"]
    end_token = summary_tokenizer.word_index["<end>"]

    target_seq = np.array([[start_token]])
    summary = []

    for _ in range(MAX_SUMMARY_LEN):
        output_tokens = decoder_model.predict(
            [target_seq, state_h, state_c]
        )

        token = np.argmax(output_tokens[0, -1, :])

        if token == end_token:
            break

        summary.append(summary_tokenizer.index_word.get(token, ""))

        target_seq = np.array([[token]])

    return " ".join(summary)
def batch_summarize(
    text_seqs,
    encoder_model,
    decoder_model,
    summary_tokenizer
):
    summaries = []
    for text_seq in text_seqs:
        summary = summarize(
            np.expand_dims(text_seq, axis=0),
            encoder_model,
            decoder_model,
            summary_tokenizer
        )
        summaries.append(summary)
    return summaries