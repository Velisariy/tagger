from fastapi import APIRouter, UploadFile, File, Form, HTTPException, status
from typing import Optional, List
from concurrent.futures import ThreadPoolExecutor
import time

from src.models import TaggingResponse, BatchTaggingResponse, TaggingResult, ErrorResponse
from src.services import get_tagger_service
from src.utils import process_uploaded_image, validate_batch_size, ImageValidationError
from src.core.config import get_config
from src.core.logging import get_logger, log_request, log_response, log_error


router = APIRouter(prefix="/tag", tags=["tagging"])
logger = get_logger(__name__)

executor = ThreadPoolExecutor(max_workers=4)


@router.post("/", response_model=TaggingResponse, responses={400: {"model": ErrorResponse}, 404: {"model": ErrorResponse}, 408: {"model": ErrorResponse}})
async def tag_image(
    file: UploadFile = File(..., description="Image file (JPEG, PNG, WebP)"),
    model: Optional[str] = Form(None, description="Model identifier"),
    threshold: Optional[float] = Form(None, ge=0.0, le=1.0, description="Confidence threshold"),
):
    config = get_config()
    tagger = get_tagger_service()

    log_request(logger, "/tag", model)

    if model is None:
        model = config.DEFAULT_MODEL

    if not tagger.is_model_available(model):
        log_error(logger, "/tag", f"Model not found: {model}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "MODEL_NOT_FOUND",
                "message": f"Model '{model}' not available",
                "details": {"available_models": config.AVAILABLE_MODELS},
            },
        )

    if threshold is None:
        threshold = config.DEFAULT_THRESHOLD

    try:
        image = process_uploaded_image(file)
    except ImageValidationError as e:
        log_error(logger, "/tag", str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": "INVALID_FORMAT",
                "message": str(e),
                "details": None,
            },
        )

    try:
        tags, processing_time_ms = tagger.tag_image(image, model, threshold)

        log_response(logger, "/tag", processing_time_ms, len(tags))

        return TaggingResponse(
            model=model,
            tags=tags,
            processing_time_ms=processing_time_ms,
        )
    except Exception as e:
        log_error(logger, "/tag", str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "error": "PROCESSING_ERROR",
                "message": str(e),
                "details": None,
            },
        )


@router.post("/batch", response_model=BatchTaggingResponse, responses={400: {"model": ErrorResponse}})
async def tag_batch(
    files: List[UploadFile] = File(..., description="Image files (max 10)"),
    model: Optional[str] = Form(None, description="Model identifier"),
    threshold: Optional[float] = Form(None, ge=0.0, le=1.0, description="Confidence threshold"),
):
    config = get_config()
    tagger = get_tagger_service()

    log_request(logger, "/tag/batch", model)

    if len(files) > config.MAX_BATCH_SIZE:
        log_error(logger, "/tag/batch", f"Batch size exceeded: {len(files)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": "BATCH_LIMIT_EXCEEDED",
                "message": f"Maximum {config.MAX_BATCH_SIZE} images per batch",
                "details": {"provided": len(files), "max": config.MAX_BATCH_SIZE},
            },
        )

    if model is None:
        model = config.DEFAULT_MODEL

    if not tagger.is_model_available(model):
        log_error(logger, "/tag/batch", f"Model not found: {model}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "MODEL_NOT_FOUND",
                "message": f"Model '{model}' not available",
                "details": {"available_models": config.AVAILABLE_MODELS},
            },
        )

    if threshold is None:
        threshold = config.DEFAULT_THRESHOLD

    start_time = time.perf_counter()
    results: List[TaggingResult] = []

    for idx, file in enumerate(files):
        try:
            image = process_uploaded_image(file)
            tags, _ = tagger.tag_image(image, model, threshold)
            results.append(TaggingResult(index=idx, tags=tags, error=None))
        except ImageValidationError as e:
            log_error(logger, "/tag/batch", f"Image {idx} validation error: {e}")
            results.append(TaggingResult(index=idx, tags=[], error=str(e)))
        except Exception as e:
            log_error(logger, "/tag/batch", f"Image {idx} processing error: {e}")
            results.append(TaggingResult(index=idx, tags=[], error=str(e)))

    total_time_ms = int((time.perf_counter() - start_time) * 1000)
    log_response(logger, "/tag/batch", total_time_ms, len(results))

    return BatchTaggingResponse(results=results, total_time_ms=total_time_ms)