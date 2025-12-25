from keras.layers import Input, Embedding, LSTM
from keras.models import Model
from utils.constants import EMBEDDING_DIM, LATENT_DIM

def build_encoder(vocab_size):
    encoder_inputs = Input(shape=(None,))
    encoder_embed = Embedding(
        vocab_size,
        EMBEDDING_DIM,
        mask_zero=True
    )(encoder_inputs)

    encoder_lstm = LSTM(
        LATENT_DIM,
        return_state=True
    )
    _, state_h, state_c = encoder_lstm(encoder_embed)

    return Model(encoder_inputs, [state_h, state_c])
