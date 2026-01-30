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

# Import project components
from utils.constants import (
    MAX_TEXT_LEN,
    MAX_SUMMARY_LEN,
    ENCODER_PATH,
    DECODER_PATH,
    LATENT_DIM,
    MODEL_DIR
)
from inference.summarize import summarize
from data.preprocessing import clean_text

# ============================================
# Global Model Cache
# ============================================
class ModelCache:
    """Singleton to hold loaded tokenizers."""
    text_tokenizer = None
    summary_tokenizer = None
    is_loaded = False

model_cache = ModelCache()


def load_tokenizers():
    """Load tokenizers into memory."""
    logger.info("Loading tokenizers...")
    start_time = time.time()
    
    try:
        text_tokenizer_path = os.path.join(MODEL_DIR, "text_tokenizer.pkl")
        summary_tokenizer_path = os.path.join(MODEL_DIR, "summary_tokenizer.pkl")
        
        # Check if tokenizer files exist
        if not os.path.exists(text_tokenizer_path):
            logger.warning(f"Text tokenizer not found at {text_tokenizer_path}")
            logger.warning("Server starting without tokenizers - /summarize will return 503")
            return
        
        if not os.path.exists(summary_tokenizer_path):
            logger.warning(f"Summary tokenizer not found at {summary_tokenizer_path}")
            logger.warning("Server starting without tokenizers - /summarize will return 503")
            return
        
        # Load tokenizers
        with open(text_tokenizer_path, "rb") as f:
            model_cache.text_tokenizer = pickle.load(f)
        with open(summary_tokenizer_path, "rb") as f:
            model_cache.summary_tokenizer = pickle.load(f)
        
        model_cache.is_loaded = True
        
        elapsed = time.time() - start_time
        logger.info(f"Tokenizers loaded successfully in {elapsed:.2f}s")
        
    except Exception as e:
        logger.error(f"Failed to load tokenizers: {e}")
        logger.warning("Server starting without tokenizers - /summarize will return 503")


def unload_tokenizers():
    """Cleanup tokenizers from memory."""
    logger.info("Unloading tokenizers...")
    model_cache.text_tokenizer = None
    model_cache.summary_tokenizer = None
    model_cache.is_loaded = False


# ============================================
# FastAPI Lifespan (Startup/Shutdown)
# ============================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    load_tokenizers()
    yield
    # Shutdown
    unload_tokenizers()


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
def generate_summary(text: str, beam_width: int = 4) -> str:
    """Generate summary using the inference module."""
    
    if not model_cache.is_loaded:
        raise RuntimeError("Tokenizers not loaded")
    
    # Clean and preprocess text
    cleaned_text = clean_text(text)
    
    # Encode text using tokenizer
    encoded_text = model_cache.text_tokenizer.encode([cleaned_text])
    
    # Generate summary using existing inference function
    summary_text = summarize(encoded_text, model_cache.summary_tokenizer, beam_width=beam_width)
    
    return summary_text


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
            beam_width=request.beam_width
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
        raise HTTPException(status_code=503, detail="Tokenizers not loaded")
    
    return {
        "encoder_path": ENCODER_PATH,
        "decoder_path": DECODER_PATH,
        "max_text_length": MAX_TEXT_LEN,
        "max_summary_length": MAX_SUMMARY_LEN,
        "latent_dimension": LATENT_DIM,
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
