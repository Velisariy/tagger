from contextlib import asynccontextmanager
from fastapi import FastAPI

from src.core.config import get_config
from src.core.logging import setup_logging, get_logger
from src.models import HealthResponse
from src.routes import tagging_router, models_router


logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    logger.info("Starting WaifuDiffusion Tagger API")
    yield
    logger.info("Shutting down WaifuDiffusion Tagger API")


app = FastAPI(
    title="WaifuDiffusion Image Tagger API",
    description="REST API for tagging images using WaifuDiffusion models",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(tagging_router)
app.include_router(models_router)


@app.get("/health", response_model=HealthResponse, tags=["health"])
async def health_check():
    config = get_config()
    return HealthResponse(
        status="healthy",
        models_loaded=True,
        gpu_available=_check_gpu_available(),
    )


def _check_gpu_available() -> bool:
    try:
        import torch
        return torch.cuda.is_available()
    except Exception:
        return False


@app.get("/", tags=["root"])
async def root():
    return {
        "service": "WaifuDiffusion Image Tagger API",
        "version": "1.0.0",
        "endpoints": ["/health", "/models", "/tag", "/tag/batch"],
    }