import logging
import time
from typing import Callable, Any
from functools import wraps

from src.core.config import get_config


def setup_logging() -> None:
    config = get_config()
    logging.basicConfig(
        level=getattr(logging, config.LOG_LEVEL.upper()),
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)


def log_request(logger: logging.Logger, endpoint: str, model: str | None = None) -> None:
    logger.info(f"Request to {endpoint} | model={model}")


def log_response(
    logger: logging.Logger,
    endpoint: str,
    processing_time_ms: int,
    tag_count: int,
) -> None:
    logger.info(
        f"Response from {endpoint} | processing_time={processing_time_ms}ms | tags={tag_count}"
    )


def log_error(logger: logging.Logger, endpoint: str, error: str) -> None:
    logger.error(f"Error in {endpoint}: {error}")


def measure_time() -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Tuple[Any, int]:
            start = time.perf_counter()
            result = func(*args, **kwargs)
            elapsed_ms = int((time.perf_counter() - start) * 1000)
            return result, elapsed_ms
        return wrapper
    return decorator