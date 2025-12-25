from keras.models import Model

def build_seq2seq(encoder, decoder):
    encoder_inputs = encoder.input
    state_h, state_c = encoder.output

    decoder_inputs = decoder.input[0]
    decoder_outputs = decoder([decoder_inputs, state_h, state_c])

    model = Model(
        [encoder_inputs, decoder_inputs],
        decoder_outputs
    )
    return model
