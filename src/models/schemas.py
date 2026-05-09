from typing import Optional, List, Any
from pydantic import BaseModel, Field, field_validator


class Tag(BaseModel):
    name: str = Field(..., description="Tag name (e.g., '1girl', 'blue_hair')")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score 0-1")


class TaggingResponse(BaseModel):
    model: str = Field(..., description="Model used for tagging")
    tags: List[Tag] = Field(default_factory=list, description="Array of detected tags")
    processing_time_ms: int = Field(..., ge=0, description="Time taken to process (milliseconds)")


class TaggingResult(BaseModel):
    index: int = Field(..., ge=0, description="Original image index (0-based)")
    tags: List[Tag] = Field(default_factory=list, description="Tags for this image")
    error: Optional[str] = Field(None, description="Error message if processing failed")


class BatchTaggingResponse(BaseModel):
    results: List[TaggingResult] = Field(..., description="Results for each image")
    total_time_ms: int = Field(..., ge=0, description="Total batch processing time")


class ModelInfo(BaseModel):
    id: str = Field(..., description="Model identifier")
    name: str = Field(..., description="Human-readable name")
    tag_count: int = Field(..., ge=0, description="Number of tags")
    version: str = Field(..., description="Model version")


class ModelListResponse(BaseModel):
    models: List[ModelInfo] = Field(..., description="List of available models")


class ErrorResponse(BaseModel):
    error: str = Field(..., description="Error type")
    message: str = Field(..., description="Human-readable error message")
    details: Optional[Any] = Field(None, description="Additional error context (optional)")


class HealthResponse(BaseModel):
    status: str = Field(..., description="Service status")
    models_loaded: bool = Field(..., description="Whether models are loaded")
    gpu_available: bool = Field(..., description="Whether GPU is available")