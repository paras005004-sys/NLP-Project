from keras.layers import Input, Embedding, LSTM, Dense
from keras.models import Model
from utils.constants import EMBEDDING_DIM, LATENT_DIM

def build_decoder(vocab_size):
    decoder_inputs = Input(shape=(None,))
    state_h_input = Input(shape=(LATENT_DIM,))
    state_c_input = Input(shape=(LATENT_DIM,))

    decoder_embed = Embedding(
        vocab_size,
        EMBEDDING_DIM,
        mask_zero=True
    )(decoder_inputs)

    decoder_lstm = LSTM(
        LATENT_DIM,
        return_sequences=True,
        return_state=True
    )

    decoder_outputs, _, _ = decoder_lstm(
        decoder_embed,
        initial_state=[state_h_input, state_c_input]
    )

    decoder_dense = Dense(vocab_size, activation="softmax")
    decoder_outputs = decoder_dense(decoder_outputs)

    return Model(
        [decoder_inputs, state_h_input, state_c_input],
        decoder_outputs
    )
