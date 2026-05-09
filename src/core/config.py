import os
from typing import List, Dict
from functools import lru_cache


class ModelInfo:
    def __init__(self, model_id: str, name: str, version: str, tag_count: int):
        self.id = model_id
        self.name = name
        self.version = version
        self.tag_count = tag_count


class Config:
    DEFAULT_MODEL: str = "SmilingWolf/wd-vit-tagger-v3"
    DEFAULT_THRESHOLD: float = 0.35
    MAX_IMAGE_SIZE_MB: int = 10
    MAX_BATCH_SIZE: int = 10
    PROCESSING_TIMEOUT_SECONDS: int = 30
    MAX_IMAGE_DIMENSION: int = 4096
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    HF_TOKEN: str = os.getenv("HF_TOKEN", "")

    MODEL_METADATA: Dict[str, Dict] = {
        "SmilingWolf/wd-swinv2-tagger-v3": {"name": "Waifu Diffusion v3 SWIN v2", "version": "3", "tag_count": 71},
        "SmilingWolf/wd-convnext-tagger-v3": {"name": "Waifu Diffusion v3 ConvNeXt", "version": "3", "tag_count": 71},
        "SmilingWolf/wd-vit-tagger-v3": {"name": "Waifu Diffusion v3 ViT", "version": "3", "tag_count": 71},
        "SmilingWolf/wd-vit-large-tagger-v3": {"name": "Waifu Diffusion v3 ViT Large", "version": "3", "tag_count": 71},
        "SmilingWolf/wd-eva02-large-tagger-v3": {"name": "Waifu Diffusion v3 EVA02 Large", "version": "3", "tag_count": 71},
        "SmilingWolf/wd-v1-4-moat-tagger-v2": {"name": "Waifu Diffusion v1.4 Moat", "version": "2", "tag_count": 75},
        "SmilingWolf/wd-v1-4-swinv2-tagger-v2": {"name": "Waifu Diffusion v1.4 SWIN v2", "version": "2", "tag_count": 75},
        "SmilingWolf/wd-v1-4-convnext-tagger-v2": {"name": "Waifu Diffusion v1.4 ConvNeXt", "version": "2", "tag_count": 75},
        "SmilingWolf/wd-v1-4-convnextv2-tagger-v2": {"name": "Waifu Diffusion v1.4 ConvNeXt v2", "version": "2", "tag_count": 75},
        "SmilingWolf/wd-v1-4-vit-tagger-v2": {"name": "Waifu Diffusion v1.4 ViT", "version": "2", "tag_count": 75},
    }

    @property
    def AVAILABLE_MODELS(self) -> List[str]:
        return list(self.MODEL_METADATA.keys())

    @classmethod
    def get_model_info(cls, model_id: str) -> ModelInfo:
        metadata = cls.MODEL_METADATA.get(model_id, {})
        return ModelInfo(
            model_id=model_id,
            name=metadata.get("name", model_id),
            version=metadata.get("version", "1.4"),
            tag_count=metadata.get("tag_count", 75),
        )


@lru_cache()
def get_config() -> Config:
    return Config()