from fastapi import APIRouter

from src.models import ModelListResponse, ModelInfo
from src.core.config import get_config
from src.core.logging import get_logger


router = APIRouter(tags=["models"])


@router.get("/models", response_model=ModelListResponse)
async def list_models():
    logger = get_logger(__name__)
    config = get_config()

    model_infos = []
    for model_id in config.AVAILABLE_MODELS:
        info = config.get_model_info(model_id)
        model_infos.append(ModelInfo(
            id=info.id,
            name=info.name,
            tag_count=info.tag_count,
            version=info.version,
        ))

    logger.info(f"Listing {len(model_infos)} available models")
    return ModelListResponse(models=model_infos)