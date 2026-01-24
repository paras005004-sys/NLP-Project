from keras.layers import Input, Embedding, LSTM
from keras.models import Model
from utils.constants import EMBEDDING_DIM, LATENT_DIM

def build_encoder(vocab_size):
    encoder_inputs = Input(shape=(None,))
    encoder_embedding = Embedding(
        vocab_size,
        EMBEDDING_DIM,
        mask_zero=False
    )(encoder_inputs)

    encoder_lstm = LSTM(
        LATENT_DIM,
        return_sequences=True,
        return_state=True,
        name="encoder_lstm",
    )
    encoder_outputs, state_h, state_c = encoder_lstm(encoder_embedding)
    return Model(
        encoder_inputs, 
        [encoder_outputs,state_h, state_c]
        )
