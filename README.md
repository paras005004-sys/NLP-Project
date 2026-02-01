# Text Summarization with Seq2Seq Attention

A deep learning-based text summarization system using an Encoder-Decoder architecture with Attention mechanism. This project includes a trained model, inference pipeline, dual API backends (FastAPI and Express.js), and a modern Next.js frontend application.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Node.js](https://img.shields.io/badge/Node.js-18+-green)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-0.128-teal)
![Express.js](https://img.shields.io/badge/Express.js-5.x-lightgrey)
![Next.js](https://img.shields.io/badge/Next.js-16-black)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Features

- **Seq2Seq Architecture**: Encoder-Decoder model with LSTM layers
- **Attention Mechanism**: Improved summary quality with Bahdanau attention
- **Beam Search Decoding**: Configurable beam width for better outputs
- **Dual API Backends**: 
  - **FastAPI** (Python) - Native Python integration
  - **Express.js** (Node.js) - JavaScript/Node.js integration
- **Modern Frontend**: Next.js application with real-time summarization
- **ROUGE Evaluation**: Built-in evaluation metrics
- **Preprocessing Pipeline**: Text cleaning and tokenization
- **Production Ready**: CORS, security headers, compression, logging

---

## Project Structure

```
DL_Project/
├── api/                        # FastAPI backend (Python)
│   ├── __init__.py
│   ├── main.py                 # API endpoints
│   └── schemas.py              # Pydantic models
│
├── express-api/                # Express.js backend (Node.js)
│   ├── server.js               # Main application entry
│   ├── package.json            # Dependencies
│   ├── routes/
│   │   ├── health.js           # Health check routes
│   │   ├── summarize.js        # Summarization routes
│   │   └── model.js            # Model info routes
│   ├── middleware/
│   │   └── validators.js       # Request validation
│   ├── services/
│   │   └── modelService.js     # Python bridge service
│   └── python/
│       └── inference_bridge.py # Python inference script
│
├── frontend/                   # Next.js frontend application
│   ├── src/
│   │   ├── app/                # Next.js App Router pages
│   │   ├── components/         # React components
│   │   └── lib/                # API service and utilities
│   ├── package.json
│   └── README.md
│
├── data/
│   ├── download_xsum.py        # Dataset downloader
│   └── preprocessing.py        # Text preprocessing
│
├── evaluation/
│   └── rouge_eval.py           # ROUGE metrics
│
├── inference/
│   ├── summarize.py            # Inference logic
│   └── test_inference.py       # Test script
│
├── models/
│   ├── encoder.py              # Encoder architecture
│   ├── decoder.py              # Decoder with attention
│   ├── attention.py            # Attention layer
│   └── saved/                  # Saved model weights
│
├── training/
│   └── trainer.py              # Training loop
│
├── utils/
│   ├── constants.py            # Configuration
│   └── tokenizer.py            # Tokenizer wrapper
│
├── .env                        # Environment variables
├── .env.example                # Environment template
├── .gitignore
├── main.py                     # Model assembly
├── requirements.txt            # Python dependencies
├── run_api.bat                 # FastAPI startup script (Windows)
├── run_express_api.bat         # Express.js startup script (Windows)
├── run_frontend.bat            # Next.js startup script (Windows)
├── run_all.bat                 # Start all services (Windows)
└── README.md
```

---

## Installation

### Prerequisites
- Python 3.13+ (required for Keras 3.x compatibility)
- Node.js 18+ (for Express.js API and Next.js frontend)
- pip / npm

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/samarthFTR/DL_Project.git
   cd DL_Project
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Node.js dependencies for Express.js API**
   ```bash
   cd express-api
   npm install
   cd ..
   ```

4. **Install Node.js dependencies for Frontend**
   ```bash
   cd frontend
   npm install
   cd ..
   ```

5. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env as needed
   ```

---

## Usage

### Quick Start (All Services)

```bash
# Windows - Start backend and frontend together
run_all.bat
```

This will start:
- Express.js backend on http://localhost:3000
- Next.js frontend on http://localhost:3001

### Option 1: FastAPI Backend (Python)

```bash
# Using the batch file (Windows)
run_api.bat

# Using uvicorn directly
python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

**FastAPI Endpoints:**
- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Option 2: Express.js Backend (Node.js)

```bash
# Using the batch file (Windows)
run_express_api.bat

# Using npm
cd express-api
npm run dev   # Development with auto-reload
npm start     # Production
```

**Express.js Endpoints:**
- API: http://localhost:3000
- Health Check: http://localhost:3000/health

### Option 3: Next.js Frontend

```bash
# Using the batch file (Windows)
run_frontend.bat

# Using npm
cd frontend
npm run dev   # Development
npm run build && npm start  # Production
```

**Frontend URL:** http://localhost:3001

---

## API Reference

### Common Endpoints (Both APIs)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Root endpoint / API info |
| `GET` | `/health` | Health check |
| `POST` | `/summarize` | Summarize single text |
| `POST` | `/summarize/batch` | Batch summarization (max 10) |
| `GET` | `/model/info` | Model configuration |

### FastAPI-Specific
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/docs` | Swagger documentation |
| `GET` | `/redoc` | ReDoc documentation |

### Express.js-Specific
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health/detailed` | Detailed health with components |
| `GET` | `/model/status` | Model loading status |
| `POST` | `/model/reload` | Reload models |

---

## Request/Response Examples

### Summarize Single Text

**Request:**
```bash
curl -X POST "http://localhost:3000/summarize" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Scientists have discovered a new species of deep-sea fish in the Pacific Ocean. The fish was found at depths of over 8000 meters with unique bioluminescent properties.",
    "beam_width": 4
  }'
```

**Response:**
```json
{
  "summary": "scientists have discovered a new species of fish in the pacific ocean",
  "original_length": 168,
  "summary_length": 64,
  "compression_ratio": 0.381,
  "processing_time_ms": 6542.35
}
```

### Batch Summarization

**Request:**
```bash
curl -X POST "http://localhost:3000/summarize/batch" \
  -H "Content-Type: application/json" \
  -d '{
    "texts": [
      "First article text to summarize...",
      "Second article text to summarize..."
    ],
    "beam_width": 4
  }'
```

**Response:**
```json
{
  "results": [
    {
      "summary": "summary of first article",
      "original_length": 150,
      "summary_length": 25,
      "processing_time_ms": 5432.12,
      "error": null
    },
    {
      "summary": "summary of second article",
      "original_length": 180,
      "summary_length": 28,
      "processing_time_ms": 4821.45,
      "error": null
    }
  ],
  "total_processing_time_ms": 10253.57,
  "count": 2
}
```

---

## Model Architecture

### Encoder
- Embedding Layer (256 dimensions)
- Bidirectional LSTM (512 units)
- Returns encoder outputs and states

### Decoder
- Embedding Layer (256 dimensions)
- LSTM with Bahdanau Attention mechanism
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

## Evaluation

Run inference tests with ROUGE evaluation:

```bash
python -m inference.test_inference
```

This will output ROUGE-1, ROUGE-2, and ROUGE-L scores.

---

## Configuration

### Environment Variables (.env)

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

# API Configuration
LOG_LEVEL=INFO

# Express.js Specific
EXPRESS_PORT=3000
NODE_ENV=development
CORS_ORIGIN=*

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:3000
```

---

## Dependencies

### Python (FastAPI)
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

### Node.js (Express.js)
```json
{
  "express": "^5.2.1",
  "cors": "^2.8.6",
  "helmet": "^8.1.0",
  "compression": "^1.8.1",
  "morgan": "^1.10.1",
  "dotenv": "^17.2.3",
  "python-shell": "^5.0.0"
}
```

### Node.js (Frontend)
```json
{
  "next": "16.1.6",
  "react": "19.2.3",
  "react-dom": "19.2.3",
  "tailwindcss": "^4",
  "typescript": "^5"
}
```

---

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License.

---

## Author

**Samarth Srivastava**

- GitHub: [@samarthFTR](https://github.com/samarthFTR)

---

## Acknowledgments

- XSum Dataset for training data
- TensorFlow/Keras team for the deep learning framework
- FastAPI for the Python web framework
- Express.js for the Node.js web framework
- Next.js for the React framework
