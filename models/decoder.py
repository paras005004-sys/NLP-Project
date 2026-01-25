from keras.layers import Input, Embedding, LSTM, Dense, Attention, Concatenate
from keras.models import Model
from utils.constants import EMBEDDING_DIM, LATENT_DIM

def build_decoder(vocab_size):
    decoder_inputs = Input(shape=(None,), name="decoder_inputs")

    encoder_outputs = Input(
        shape=(None, LATENT_DIM),
        name="encoder_outputs"
    )
    state_h_input = Input(shape=(LATENT_DIM,), name="state_h")
    state_c_input = Input(shape=(LATENT_DIM,), name="state_c")

    decoder_embedding = Embedding(
        vocab_size,
        EMBEDDING_DIM,
        mask_zero=False,
        name="decoder_embedding"
    )(decoder_inputs)

    decoder_lstm = LSTM(
        LATENT_DIM,
        return_sequences=True,
        return_state=True,
        name="decoder_lstm"
    )
    decoder_outputs, state_h_out, state_c_out = decoder_lstm(
        decoder_embedding,
        initial_state=[state_h_input, state_c_input]
    )

    attention = Attention(name="attention_layer")
    context_vector = attention(
        [decoder_outputs, encoder_outputs]
    )

    decoder_combined_context = Concatenate(axis=-1)(
        [decoder_outputs, context_vector]
    )

    decoder_dense = Dense(
        vocab_size,
        activation="softmax",
        name="output_dense"
    )
    decoder_outputs = decoder_dense(decoder_combined_context)

    return Model(
        [decoder_inputs, encoder_outputs, state_h_input, state_c_input],
        [decoder_outputs, state_h_out, state_c_out]
    )
