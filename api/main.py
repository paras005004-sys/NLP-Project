# ============================================
# FastAPI Backend for Text Summarization
# ============================================

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, validator
from contextlib import asynccontextmanager
from typing import Optional
import pickle
import numpy as np
import time
import logging
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Import model components
from keras.models import load_model
from utils.constants import (
    MAX_TEXT_LEN,
    MAX_SUMMARY_LEN,
    ENCODER_PATH,
    DECODER_PATH,
    LATENT_DIM,
    MODEL_DIR
)

# ============================================
# Global Model Cache
# ============================================
class ModelCache:
    """Singleton to hold loaded models and tokenizers."""
    encoder_model = None
    decoder_model = None
    text_tokenizer = None
    summary_tokenizer = None
    has_states = None
    is_loaded = False

model_cache = ModelCache()


def load_models():
    """Load all models and tokenizers into memory."""
    logger.info("Loading models and tokenizers...")
    start_time = time.time()
    
    try:
        # Check if model files exist
        if not os.path.exists(ENCODER_PATH):
            logger.warning(f"Encoder model not found at {ENCODER_PATH}")
            logger.warning("Server starting without models - /summarize will return 503")
            return
        
        if not os.path.exists(DECODER_PATH):
            logger.warning(f"Decoder model not found at {DECODER_PATH}")
            logger.warning("Server starting without models - /summarize will return 503")
            return
        
        # Load encoder and decoder
        model_cache.encoder_model = load_model(ENCODER_PATH)
        model_cache.decoder_model = load_model(DECODER_PATH)
        
        # Load tokenizers
        with open(f"{MODEL_DIR}/text_tokenizer.pkl", "rb") as f:
            model_cache.text_tokenizer = pickle.load(f)
        with open(f"{MODEL_DIR}/summary_tokenizer.pkl", "rb") as f:
            model_cache.summary_tokenizer = pickle.load(f)
        
        # Detect decoder architecture
        test_output = model_cache.decoder_model.predict(
            [np.array([[0]]), np.zeros((1, 1, LATENT_DIM)), np.zeros((1, LATENT_DIM)), np.zeros((1, LATENT_DIM))],
            verbose=0
        )
        model_cache.has_states = isinstance(test_output, list) and len(test_output) == 3
        model_cache.is_loaded = True
        
        elapsed = time.time() - start_time
        logger.info(f"Models loaded successfully in {elapsed:.2f}s")
        
    except Exception as e:
        logger.error(f"Failed to load models: {e}")
        logger.warning("Server starting without models - /summarize will return 503")
        # Don't raise - allow server to start for API docs access


def unload_models():
    """Cleanup models from memory."""
    logger.info("Unloading models...")
    model_cache.encoder_model = None
    model_cache.decoder_model = None
    model_cache.text_tokenizer = None
    model_cache.summary_tokenizer = None
    model_cache.is_loaded = False


# ============================================
# FastAPI Lifespan (Startup/Shutdown)
# ============================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    load_models()
    yield
    # Shutdown
    unload_models()


# ============================================
# FastAPI App Configuration
# ============================================
app = FastAPI(
    title="Text Summarization API",
    description="AI-powered text summarization using Seq2Seq with Attention",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================
# Request/Response Models
# ============================================
class SummarizeRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=10,
        max_length=10000,
        description="The text to summarize"
    )
    beam_width: Optional[int] = Field(
        default=4,
        ge=1,
        le=10,
        description="Beam width for beam search decoding"
    )
    max_length: Optional[int] = Field(
        default=None,
        ge=10,
        le=100,
        description="Maximum summary length (optional)"
    )
    
    @validator('text')
    def text_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Text cannot be empty or whitespace only')
        return v.strip()

    class Config:
        json_schema_extra = {
            "example": {
                "text": "Scientists have discovered a new species of deep-sea fish in the Pacific Ocean. The fish, named Luminara abyssalis, was found at depths of over 8,000 meters. Researchers say it has unique bioluminescent properties that allow it to communicate with other fish in the complete darkness of the ocean floor.",
                "beam_width": 4
            }
        }


class SummarizeResponse(BaseModel):
    summary: str = Field(..., description="Generated summary")
    original_length: int = Field(..., description="Character count of original text")
    summary_length: int = Field(..., description="Character count of summary")
    compression_ratio: float = Field(..., description="Compression ratio achieved")
    processing_time_ms: float = Field(..., description="Processing time in milliseconds")


class HealthResponse(BaseModel):
    status: str
    models_loaded: bool
    version: str


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None


# ============================================
# Summarization Logic
# ============================================
def generate_summary(text: str, beam_width: int = 4, max_len: Optional[int] = None) -> str:
    """Generate summary using beam search decoding."""
    
    if not model_cache.is_loaded:
        raise RuntimeError("Models not loaded")
    
    # Tokenize input
    input_seq = model_cache.text_tokenizer.encode([text])
    input_seq = np.array(input_seq)
    
    # Get encoder outputs
    encoder_outputs, state_h, state_c = model_cache.encoder_model.predict(input_seq, verbose=0)
    
    # Build vocabulary mappings
    vocab = model_cache.summary_tokenizer.vectorizer.get_vocabulary()
    index_word = dict(enumerate(vocab))
    word_index = {w: i for i, w in index_word.items()}
    
    start_token = word_index.get("start")
    end_token = word_index.get("end")
    
    if start_token is None or end_token is None:
        raise ValueError("start/end token missing from vocabulary")
    
    # Penalty words for more informative summaries
    BAD_WORDS = {"great", "good", "love", "yum", "nice", "product"}
    
    # Beam search
    max_summary_len = max_len or MAX_SUMMARY_LEN
    beams = [([start_token], 0.0, state_h, state_c, set())]
    
    for step in range(max_summary_len):
        new_beams = []
        
        for tokens, score, h, c, coverage in beams:
            if tokens[-1] == end_token:
                new_beams.append((tokens, score, h, c, coverage))
                continue
            
            target_seq = np.array([[tokens[-1]]])
            
            decoder_output = model_cache.decoder_model.predict(
                [target_seq, encoder_outputs, h, c],
                verbose=0
            )
            
            if model_cache.has_states:
                output_tokens, new_h, new_c = decoder_output
            else:
                output_tokens = decoder_output
                new_h, new_c = h, c
            
            probs = output_tokens[0, -1, :].astype("float64")
            
            # Repetition penalty
            for t in tokens:
                probs[t] *= 0.5
            
            # Generic word penalty
            for w in BAD_WORDS:
                idx = word_index.get(w)
                if idx is not None:
                    probs[idx] *= 0.3
            
            # Normalize
            probs /= probs.sum() + 1e-9
            
            top_indices = np.argsort(probs)[-beam_width:]
            
            for idx in top_indices:
                p = probs[idx]
                if p <= 0:
                    continue
                
                new_tokens = tokens + [idx]
                new_score = score + np.log(p + 1e-9)
                
                # Coverage penalty
                new_coverage = coverage.copy()
                if idx in new_coverage:
                    new_score -= 1.0
                new_coverage.add(idx)
                
                length_penalty = (len(new_tokens) ** 0.7)
                final_score = new_score / length_penalty
                
                new_beams.append((new_tokens, final_score, new_h, new_c, new_coverage))
        
        beams = sorted(new_beams, key=lambda x: x[1], reverse=True)[:beam_width]
    
    best_tokens = beams[0][0]
    
    summary_words = [
        index_word.get(t, "")
        for t in best_tokens
        if t not in (start_token, end_token, 0)
    ]
    
    return " ".join(summary_words)


# ============================================
# API Endpoints
# ============================================
@app.get("/", tags=["Root"])
async def root():
    """API root endpoint."""
    return {
        "message": "Text Summarization API",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Check API and model health status."""
    return HealthResponse(
        status="healthy" if model_cache.is_loaded else "unhealthy",
        models_loaded=model_cache.is_loaded,
        version="1.0.0"
    )


@app.post(
    "/summarize",
    response_model=SummarizeResponse,
    responses={
        400: {"model": ErrorResponse, "description": "Invalid input"},
        500: {"model": ErrorResponse, "description": "Server error"},
        503: {"model": ErrorResponse, "description": "Models not loaded"}
    },
    tags=["Summarization"]
)
async def summarize_text(request: SummarizeRequest):
    """
    Generate a summary for the provided text.
    
    - **text**: The input text to summarize (10-10000 characters)
    - **beam_width**: Beam search width (1-10, default: 4)
    - **max_length**: Maximum summary length (optional, 10-100)
    """
    
    if not model_cache.is_loaded:
        raise HTTPException(
            status_code=503,
            detail="Models are not loaded. Please try again later."
        )
    
    try:
        start_time = time.time()
        
        summary = generate_summary(
            text=request.text,
            beam_width=request.beam_width,
            max_len=request.max_length
        )
        
        elapsed_ms = (time.time() - start_time) * 1000
        
        original_len = len(request.text)
        summary_len = len(summary)
        compression = round(summary_len / original_len, 4) if original_len > 0 else 0
        
        return SummarizeResponse(
            summary=summary,
            original_length=original_len,
            summary_length=summary_len,
            compression_ratio=compression,
            processing_time_ms=round(elapsed_ms, 2)
        )
        
    except ValueError as e:
        logger.warning(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Summarization error: {e}")
        raise HTTPException(status_code=500, detail="An error occurred during summarization")


@app.post("/summarize/batch", tags=["Summarization"])
async def summarize_batch(texts: list[str], beam_width: int = 4):
    """
    Summarize multiple texts in a single request.
    Limited to 10 texts per batch.
    """
    
    if not model_cache.is_loaded:
        raise HTTPException(status_code=503, detail="Models not loaded")
    
    if len(texts) > 10:
        raise HTTPException(status_code=400, detail="Maximum 10 texts per batch")
    
    if len(texts) == 0:
        raise HTTPException(status_code=400, detail="At least one text required")
    
    results = []
    total_start = time.time()
    
    for text in texts:
        try:
            start = time.time()
            summary = generate_summary(text, beam_width)
            elapsed = (time.time() - start) * 1000
            
            results.append({
                "summary": summary,
                "original_length": len(text),
                "summary_length": len(summary),
                "processing_time_ms": round(elapsed, 2),
                "error": None
            })
        except Exception as e:
            results.append({
                "summary": None,
                "error": str(e)
            })
    
    total_elapsed = (time.time() - total_start) * 1000
    
    return {
        "results": results,
        "total_processing_time_ms": round(total_elapsed, 2),
        "count": len(texts)
    }


@app.get("/model/info", tags=["Model"])
async def model_info():
    """Get information about the loaded model."""
    
    if not model_cache.is_loaded:
        raise HTTPException(status_code=503, detail="Models not loaded")
    
    return {
        "encoder_path": ENCODER_PATH,
        "decoder_path": DECODER_PATH,
        "max_text_length": MAX_TEXT_LEN,
        "max_summary_length": MAX_SUMMARY_LEN,
        "latent_dimension": LATENT_DIM,
        "has_state_outputs": model_cache.has_states,
        "text_vocab_size": len(model_cache.text_tokenizer.get_vocab()),
        "summary_vocab_size": len(model_cache.summary_tokenizer.get_vocab())
    }


# ============================================
# Error Handlers
# ============================================
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "detail": str(exc)}
    )


# ============================================
# Run with Uvicorn
# ============================================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
