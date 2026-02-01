# Express.js Text Summarization API

A Node.js/Express.js backend for text summarization using the trained Seq2Seq model with Attention mechanism.

## Features

- **RESTful API** for text summarization
- **Batch processing** support (up to 10 texts)
- **Health monitoring** endpoints
- **Model info** endpoint
- **CORS enabled** for cross-origin requests
- **Security headers** with Helmet
- **Request compression** with gzip
- **Request logging** with Morgan
- **Python bridge** for inference using the trained model

## Prerequisites

- Node.js >= 18.0.0
- Python 3.8+ with trained model
- Trained tokenizers (`text_tokenizer.pkl`, `summary_tokenizer.pkl`)
- Trained models (`encoder.keras`, `decoder.keras`)

## Installation

```bash
cd express-api
npm install
```

## Configuration

Copy `.env.example` to `.env` and configure:

```bash
EXPRESS_PORT=3000      # Server port
NODE_ENV=development   # Environment (development/production)
CORS_ORIGIN=*          # CORS allowed origins
PYTHON_PATH=python     # Path to Python executable
```

## Running the Server

### Development (with auto-reload)
```bash
npm run dev
```

### Production
```bash
npm start
```

### Using the batch file (Windows)
```bash
../run_express_api.bat
```

## API Endpoints

### Root
- `GET /` - API information

### Health
- `GET /health` - Basic health check
- `GET /health/detailed` - Detailed health with all components

### Summarization
- `POST /summarize` - Summarize a single text
- `POST /summarize/batch` - Summarize multiple texts (max 10)

### Model
- `GET /model/info` - Get model information
- `GET /model/status` - Get model loading status
- `POST /model/reload` - Reload models

## Request Examples

### Summarize Single Text
```bash
curl -X POST http://localhost:3000/summarize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Scientists have discovered a new species of deep-sea fish in the Pacific Ocean. The fish, named Luminara abyssalis, was found at depths of over 8,000 meters.",
    "beam_width": 4
  }'
```

### Batch Summarization
```bash
curl -X POST http://localhost:3000/summarize/batch \
  -H "Content-Type: application/json" \
  -d '{
    "texts": ["First text to summarize...", "Second text to summarize..."],
    "beam_width": 4
  }'
```

## Response Format

### Success Response
```json
{
  "summary": "Generated summary text",
  "original_length": 158,
  "summary_length": 25,
  "compression_ratio": 0.1582,
  "processing_time_ms": 1234.56
}
```

### Error Response
```json
{
  "error": "Error type",
  "detail": "Detailed error message"
}
```

## Architecture

```
express-api/
├── server.js              # Main application entry
├── routes/
│   ├── index.js           # Route exports
│   ├── health.js          # Health check routes
│   ├── summarize.js       # Summarization routes
│   └── model.js           # Model management routes
├── middleware/
│   └── validators.js      # Request validation
├── services/
│   └── modelService.js    # Python bridge service
└── python/
    └── inference_bridge.py # Python inference script
```

## Dependencies

| Package | Version | Description |
|---------|---------|-------------|
| express | ^5.2.1 | Web framework |
| cors | ^2.8.6 | Cross-origin resource sharing |
| helmet | ^8.1.0 | Security headers |
| compression | ^1.8.1 | Response compression |
| morgan | ^1.10.1 | HTTP request logger |
| dotenv | ^17.2.3 | Environment variables |
| python-shell | ^5.0.0 | Python integration |

## License

ISC
