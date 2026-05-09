from fastapi import APIRouter

from src.models import ModelListResponse, ModelInfo, HealthResponse
from src.services import get_tagger_service
from src.core.logging import get_logger


router = APIRouter(tags=["models"])


@router.get("/models", response_model=ModelListResponse)
async def list_models():
    logger = get_logger(__name__)
    tagger = get_tagger_service()
    available = tagger.get_available_models()

    model_infos = []
    for model_id in available:
        model_infos.append(ModelInfo(
            id=model_id,
            name=_get_model_display_name(model_id),
            tag_count=_get_model_tag_count(model_id),
            version=_get_model_version(model_id),
        ))

    logger.info(f"Listing {len(model_infos)} available models")
    return ModelListResponse(models=model_infos)


def _get_model_display_name(model_id: str) -> str:
    name_map = {
        "SmilingWolf/wd-swinv2-tagger-v3": "Waifu Diffusion v3 SWIN v2",
        "SmilingWolf/wd-convnext-tagger-v3": "Waifu Diffusion v3 ConvNeXt",
        "SmilingWolf/wd-vit-tagger-v3": "Waifu Diffusion v3 ViT",
        "SmilingWolf/wd-vit-large-tagger-v3": "Waifu Diffusion v3 ViT Large",
        "SmilingWolf/wd-eva02-large-tagger-v3": "Waifu Diffusion v3 EVA02 Large",
        "SmilingWolf/wd-v1-4-moat-tagger-v2": "Waifu Diffusion v1.4 Moat",
        "SmilingWolf/wd-v1-4-swinv2-tagger-v2": "Waifu Diffusion v1.4 SWIN v2",
        "SmilingWolf/wd-v1-4-convnext-tagger-v2": "Waifu Diffusion v1.4 ConvNeXt",
        "SmilingWolf/wd-v1-4-convnextv2-tagger-v2": "Waifu Diffusion v1.4 ConvNeXt v2",
        "SmilingWolf/wd-v1-4-vit-tagger-v2": "Waifu Diffusion v1.4 ViT",
    }
    return name_map.get(model_id, model_id)


def _get_model_version(model_id: str) -> str:
    if "-v3" in model_id:
        return "3"
    if "-v2" in model_id:
        return "2"
    return "1.4"


def _get_model_tag_count(model_id: str) -> int:
    if "-v3" in model_id:
        return 71
    if "-v2" in model_id:
        return 75
    return 75