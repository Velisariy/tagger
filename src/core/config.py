import os
from typing import List
from functools import lru_cache


class Config:
    DEFAULT_MODEL: str = "SmilingWolf/wd-vit-tagger-v3"

    AVAILABLE_MODELS: List[str] = [
        "SmilingWolf/wd-swinv2-tagger-v3",
        "SmilingWolf/wd-convnext-tagger-v3",
        "SmilingWolf/wd-vit-tagger-v3",
        "SmilingWolf/wd-vit-large-tagger-v3",
        "SmilingWolf/wd-eva02-large-tagger-v3",
        "SmilingWolf/wd-v1-4-moat-tagger-v2",
        "SmilingWolf/wd-v1-4-swinv2-tagger-v2",
        "SmilingWolf/wd-v1-4-convnext-tagger-v2",
        "SmilingWolf/wd-v1-4-convnextv2-tagger-v2",
        "SmilingWolf/wd-v1-4-vit-tagger-v2",
    ]

    DEFAULT_THRESHOLD: float = 0.35
    MAX_IMAGE_SIZE_MB: int = 10
    MAX_BATCH_SIZE: int = 10

    PROCESSING_TIMEOUT_SECONDS: int = 30

    MAX_IMAGE_DIMENSION: int = 4096

    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")


@lru_cache()
def get_config() -> Config:
    return Config()