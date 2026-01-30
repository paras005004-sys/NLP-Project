# 📝 Text Summarization with Seq2Seq Attention

A deep learning-based text summarization system using an Encoder-Decoder architecture with Attention mechanism. This project includes a trained model, inference pipeline, and a FastAPI backend for serving predictions.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-0.128-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🚀 Features

- **Seq2Seq Architecture**: Encoder-Decoder model with LSTM layers
- **Attention Mechanism**: Improved summary quality with attention
- **Beam Search Decoding**: Configurable beam width for better outputs
- **FastAPI Backend**: Production-ready REST API
- **ROUGE Evaluation**: Built-in evaluation metrics
- **Preprocessing Pipeline**: Text cleaning and tokenization

---

## 📁 Project Structure

```
DL_Project/
├── api/                      # FastAPI backend
│   ├── __init__.py
│   ├── main.py               # API endpoints
│   └── schemas.py            # Pydantic models
├── data/
│   ├── download_xsum.py      # Dataset downloader
│   └── preprocessing.py      # Text preprocessing
├── evaluation/
│   └── rouge_eval.py         # ROUGE metrics
├── inference/
│   ├── summarize.py          # Inference logic
│   └── test_inference.py     # Test script
├── models/
│   ├── encoder.py            # Encoder architecture
│   ├── decoder.py            # Decoder with attention
│   ├── attention.py          # Attention layer
│   └── saved/                # Saved model weights
├── training/
│   └── trainer.py            # Training loop
├── utils/
│   ├── constants.py          # Configuration
│   └── tokenizer.py          # Tokenizer wrapper
├── .env                      # Environment variables
├── .env.example              # Environment template
├── .gitignore
├── main.py                   # Model assembly
├── requirements.txt
├── run_api.bat               # API startup script
└── README.md
```

---

## 🛠️ Installation

### Prerequisites
- Python 3.13+ (required for Keras 3.x compatibility)
- pip

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/samarthFTR/DL_Project.git
   cd DL_Project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env as needed
   ```

---

## 🎯 Usage

### Running the API

```bash
# Option 1: Using the batch file (Windows)
run_api.bat

# Option 2: Using uvicorn directly
python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Root endpoint |
| `GET` | `/health` | Health check |
| `GET` | `/docs` | Swagger documentation |
| `POST` | `/summarize` | Summarize single text |
| `POST` | `/summarize/batch` | Batch summarization |
| `GET` | `/model/info` | Model configuration |

### Example Request

```bash
curl -X POST "http://localhost:8000/summarize" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Scientists have discovered a new species of deep-sea fish in the Pacific Ocean. The fish was found at depths of over 8000 meters with unique bioluminescent properties.",
    "beam_width": 4
  }'
```

### Example Response

```json
{
  "summary": "scientists have discovered a new species of fish in the pacific ocean",
  "original_length": 168,
  "summary_length": 64,
  "compression_ratio": 0.381,
  "processing_time_ms": 6542.35
}
```

---

## 🧠 Model Architecture

### Encoder
- Embedding Layer (256 dimensions)
- Bidirectional LSTM (512 units)
- Returns encoder outputs and states

### Decoder
- Embedding Layer (256 dimensions)
- LSTM with Attention mechanism
- Dense output layer with softmax

### Training Configuration
| Parameter | Value |
|-----------|-------|
| Embedding Dim | 256 |
| Latent Dim | 512 |
| Max Text Length | 400 |
| Max Summary Length | 60 |
| Text Vocab Size | 50,000 |
| Summary Vocab Size | 10,000 |
| Batch Size | 64 |
| Epochs | 20 |

---

## 📊 Evaluation

Run inference tests with ROUGE evaluation:

```bash
python -m inference.test_inference
```

This will output ROUGE-1, ROUGE-2, and ROUGE-L scores.

---

## 🔧 Configuration

Environment variables (`.env`):

```env
# Model Configuration
EMBEDDING_DIM=256
LATENT_DIM=512
MAX_TEXT_LEN=400
MAX_SUMMARY_LEN=60

# Training
BATCH_SIZE=64
EPOCHS=20
LEARNING_RATE=0.001

# Paths
MODEL_DIR=models/saved
RAW_DATA_PATH=data/preprocessed/xsum_train.csv

# API
LOG_LEVEL=INFO
```

---

## 📦 Dependencies

```
tensorflow
pandas
datasets
tqdm
rouge-score
numpy
fastapi
uvicorn[standard]
python-dotenv
pydantic
python-multipart
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👤 Author

**Samarth Srivastava**

- GitHub: [@samarthFTR](https://github.com/samarthFTR)

---

## 🙏 Acknowledgments

- XSum Dataset for training data
- TensorFlow/Keras team for the deep learning framework
- FastAPI for the excellent web framework
