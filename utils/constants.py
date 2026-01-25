EMBEDDING_DIM = 256
LATENT_DIM = 512

MAX_TEXT_LEN = 400
MAX_SUMMARY_LEN = 60

TEXT_VOCAB_SIZE = 50000
SUMMARY_VOCAB_SIZE = 10000
BATCH_SIZE = 64
EPOCHS = 20 

# data paths
RAW_DATA_PATH = "data/preprocessed/xsum_train.csv"
VALIDATION_DATA_PATH = "data/preprocessed/xsum_val.csv"

# model save paths
MODEL_DIR = "models/saved"
ENCODER_PATH = f"{MODEL_DIR}/encoder.keras"
DECODER_PATH = f"{MODEL_DIR}/decoder.keras"
SEQ2SEQ_PATH = f"{MODEL_DIR}/seq2seq.h5"
