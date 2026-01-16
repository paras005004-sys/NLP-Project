from keras.layers import Input, Embedding, LSTM, Dense
from keras.models import Model

def build_seq2seq(
    text_vocab_size,
    summary_vocab_size,
    embedding_dim=256,
    latent_dim=256
):
    # -------- Encoder --------
    encoder_inputs = Input(shape=(None,), name="encoder_inputs")

    encoder_embedding = Embedding(
        input_dim=text_vocab_size,
        output_dim=embedding_dim,
        mask_zero=True,
        name="encoder_embedding"
    )(encoder_inputs)

    encoder_lstm = LSTM(
        latent_dim,
        return_state=True,
        name="encoder_lstm"
    )

    _, state_h, state_c = encoder_lstm(encoder_embedding)

    encoder_states = [state_h, state_c]

    # -------- Decoder --------
    decoder_inputs = Input(shape=(None,), name="decoder_inputs")

    decoder_embedding = Embedding(
        input_dim=summary_vocab_size,
        output_dim=embedding_dim,
        mask_zero=True,
        name="decoder_embedding"
    )(decoder_inputs)

    decoder_lstm = LSTM(
        latent_dim,
        return_sequences=True,
        return_state=True,
        name="decoder_lstm"
    )

    decoder_outputs, _, _ = decoder_lstm(
        decoder_embedding,
        initial_state=encoder_states
    )

    decoder_dense = Dense(summary_vocab_size, activation="softmax")
    decoder_outputs = decoder_dense(decoder_outputs)

    # -------- Final Model --------
    model = Model(
        [encoder_inputs, decoder_inputs],
        decoder_outputs
    )

    return model
