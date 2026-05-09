from fastmcp import FastMCP

from src.services import get_tagger_service
from src.core.config import get_config
from src.utils import process_uploaded_image, ImageValidationError
from io import BytesIO
from PIL import Image


mcp = FastMCP("WaifuDiffusion Tagger")


@mcp.tool()
def tag_image(image_bytes: bytes, model: str | None = None, threshold: float = 0.35) -> dict:
    config = get_config()
    tagger = get_tagger_service()

    model = model or config.DEFAULT_MODEL

    if not tagger.is_model_available(model):
        return {
            "error": "MODEL_NOT_FOUND",
            "message": f"Model '{model}' not available",
            "available_models": config.AVAILABLE_MODELS,
        }

    try:
        image = Image.open(BytesIO(image_bytes))
        image.load()
        tags, processing_time_ms = tagger.tag_image(image, model, threshold)

        return {
            "model": model,
            "tags": [{"name": t.name, "confidence": t.confidence} for t in tags],
            "processing_time_ms": processing_time_ms,
        }
    except Exception as e:
        return {"error": "PROCESSING_ERROR", "message": str(e)}


@mcp.tool()
def get_available_models() -> list[dict]:
    config = get_config()
    return [
        {"id": config.get_model_info(m).id, "name": config.get_model_info(m).name}
        for m in config.AVAILABLE_MODELS
    ]


@mcp.tool()
def batch_tag_images(image_bytes_list: list[bytes], model: str | None = None, threshold: float = 0.35) -> dict:
    import time

    config = get_config()
    tagger = get_tagger_service()
    model = model or config.DEFAULT_MODEL

    if not tagger.is_model_available(model):
        return {"error": "MODEL_NOT_FOUND", "message": f"Model '{model}' not available"}

    if len(image_bytes_list) > config.MAX_BATCH_SIZE:
        return {"error": "BATCH_LIMIT_EXCEEDED", "message": f"Maximum {config.MAX_BATCH_SIZE} images per batch"}

    start_time = time.perf_counter()
    results = []

    for idx, image_bytes in enumerate(image_bytes_list):
        try:
            image = Image.open(BytesIO(image_bytes))
            image.load()
            tags, _ = tagger.tag_image(image, model, threshold)
            results.append({
                "index": idx,
                "tags": [{"name": t.name, "confidence": t.confidence} for t in tags],
                "error": None,
            })
        except Exception as e:
            results.append({
                "index": idx,
                "tags": [],
                "error": str(e),
            })

    total_time_ms = int((time.perf_counter() - start_time) * 1000)
    return {"results": results, "total_time_ms": total_time_ms}


if __name__ == "__main__":
    mcp.run(transport="stdio")