import io
from typing import Tuple, List
from PIL import Image
from fastapi import UploadFile

from src.core.config import get_config


class ImageValidationError(Exception):
    pass


ALLOWED_FORMATS = {"jpeg", "jpg", "png", "webp"}
MAX_DIMENSION = get_config().MAX_IMAGE_DIMENSION


def validate_image_format(file: UploadFile) -> str:
    filename = file.filename or ""
    extension = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if extension not in ALLOWED_FORMATS:
        raise ImageValidationError(
            f"Unsupported image format. Supported: JPEG, PNG, WebP. Provided: {extension}"
        )
    return extension


def load_image_from_upload(file: UploadFile) -> Image.Image:
    content = file.file.read()

    if len(content) > get_config().MAX_IMAGE_SIZE_MB * 1024 * 1024:
        raise ImageValidationError(
            f"Image exceeds maximum size of {get_config().MAX_IMAGE_SIZE_MB}MB"
        )

    try:
        image = Image.open(io.BytesIO(content))
        image.load()
        return image
    except Exception as e:
        raise ImageValidationError(f"Failed to load image: {str(e)}")


def validate_image_dimensions(image: Image.Image) -> None:
    width, height = image.size
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ImageValidationError(
            f"Image dimensions {width}x{height} exceed maximum of {MAX_DIMENSION}x{MAX_DIMENSION}"
        )


def prepare_image_for_model(image: Image.Image) -> Image.Image:
    if image.mode != "RGB":
        image = image.convert("RGB")
    return image


def process_uploaded_image(file: UploadFile) -> Image.Image:
    validate_image_format(file)
    image = load_image_from_upload(file)
    validate_image_dimensions(image)
    image = prepare_image_for_model(image)
    return image


def validate_batch_size(files: List[UploadFile]) -> None:
    max_batch = get_config().MAX_BATCH_SIZE
    if len(files) > max_batch:
        raise ImageValidationError(
            f"Maximum {max_batch} images per batch. Provided: {len(files)}"
        )