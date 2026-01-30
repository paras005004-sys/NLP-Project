# ============================================
# Pydantic Schemas for API
# ============================================

from pydantic import BaseModel, Field, validator
from typing import Optional, List


# ============================================
# Request Schemas
# ============================================
class SummarizeRequest(BaseModel):
    """Request schema for single text summarization."""
    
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
        description="Beam width for beam search decoding (higher = better quality, slower)"
    )
    max_length: Optional[int] = Field(
        default=None,
        ge=10,
        le=100,
        description="Maximum summary length in tokens"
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


class BatchSummarizeRequest(BaseModel):
    """Request schema for batch text summarization."""
    
    texts: List[str] = Field(
        ...,
        min_items=1,
        max_items=10,
        description="List of texts to summarize (max 10)"
    )
    beam_width: Optional[int] = Field(
        default=4,
        ge=1,
        le=10,
        description="Beam width for beam search decoding"
    )
    
    @validator('texts')
    def validate_texts(cls, v):
        for i, text in enumerate(v):
            if not text.strip():
                raise ValueError(f'Text at index {i} cannot be empty')
            if len(text) < 10:
                raise ValueError(f'Text at index {i} must be at least 10 characters')
            if len(text) > 10000:
                raise ValueError(f'Text at index {i} must not exceed 10000 characters')
        return [t.strip() for t in v]

    class Config:
        json_schema_extra = {
            "example": {
                "texts": [
                    "Scientists have discovered a new species of fish in the Pacific Ocean.",
                    "The stock market reached new highs today as investors remain optimistic."
                ],
                "beam_width": 4
            }
        }


# ============================================
# Response Schemas
# ============================================
class SummarizeResponse(BaseModel):
    """Response schema for single text summarization."""
    
    summary: str = Field(..., description="Generated summary text")
    original_length: int = Field(..., description="Character count of original text")
    summary_length: int = Field(..., description="Character count of summary")
    compression_ratio: float = Field(..., description="Compression ratio (summary/original)")
    processing_time_ms: float = Field(..., description="Processing time in milliseconds")


class BatchResultItem(BaseModel):
    """Single result in batch summarization response."""
    
    summary: Optional[str] = Field(None, description="Generated summary (null if error)")
    original_length: Optional[int] = Field(None, description="Character count of original")
    summary_length: Optional[int] = Field(None, description="Character count of summary")
    processing_time_ms: Optional[float] = Field(None, description="Processing time in ms")
    error: Optional[str] = Field(None, description="Error message if failed")


class BatchSummarizeResponse(BaseModel):
    """Response schema for batch summarization."""
    
    results: List[BatchResultItem] = Field(..., description="List of summarization results")
    total_processing_time_ms: float = Field(..., description="Total processing time")
    count: int = Field(..., description="Number of texts processed")
    success_count: int = Field(..., description="Number of successful summaries")
    error_count: int = Field(..., description="Number of failed summaries")


class HealthResponse(BaseModel):
    """Health check response."""
    
    status: str = Field(..., description="Health status: healthy/unhealthy")
    models_loaded: bool = Field(..., description="Whether models are loaded")
    version: str = Field(..., description="API version")
    uptime_seconds: Optional[float] = Field(None, description="Server uptime")


class ModelInfoResponse(BaseModel):
    """Model information response."""
    
    encoder_path: str
    decoder_path: str
    max_text_length: int
    max_summary_length: int
    latent_dimension: int
    has_state_outputs: bool
    text_vocab_size: int
    summary_vocab_size: int


class ErrorResponse(BaseModel):
    """Error response schema."""
    
    error: str = Field(..., description="Error type or message")
    detail: Optional[str] = Field(None, description="Detailed error description")
    status_code: Optional[int] = Field(None, description="HTTP status code")
