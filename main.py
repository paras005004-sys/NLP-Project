from models.encoder import build_encoder
from models.decoder import build_decoder
from models.seq2seq import build_seq2seq
from utils.constants import TEXT_VOCAB_SIZE, SUMMARY_VOCAB_SIZE

encoder = build_encoder(TEXT_VOCAB_SIZE)
decoder = build_decoder(SUMMARY_VOCAB_SIZE)

model = build_seq2seq(encoder, decoder)
print(model.summary())