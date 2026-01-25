from keras.models import Model
from models.encoder import build_encoder
from models.decoder import build_decoder
from utils.constants import TEXT_VOCAB_SIZE, SUMMARY_VOCAB_SIZE
import warnings
import numpy as np

warnings.filterwarnings("ignore", category=UserWarning)
# Encoder
encoder = build_encoder(TEXT_VOCAB_SIZE)
encoder_inputs = encoder.input
encoder_outputs, state_h, state_c = encoder.output

# Decoder
decoder = build_decoder(SUMMARY_VOCAB_SIZE)
decoder_inputs, _, _, _ = decoder.input

decoder_outputs_all = decoder(
    [decoder_inputs, encoder_outputs, state_h, state_c]
)

# Decoder returns [outputs, state_h, state_c], we only need outputs for training
decoder_outputs = decoder_outputs_all[0]

# Final training model
model = Model(
    [encoder_inputs, decoder_inputs],
    decoder_outputs
)

print(model.summary())


