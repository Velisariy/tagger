import time
from typing import List, Optional, Dict
from PIL import Image
import numpy as np
import pandas as pd
import onnxruntime as rt
import huggingface_hub

from src.core.config import get_config
from src.core.logging import get_logger
from src.models import Tag


logger = get_logger(__name__)

MODEL_FILENAME = "model.onnx"
LABEL_FILENAME = "selected_tags.csv"


def load_labels(dataframe) -> tuple:
    name_series = dataframe["name"]
    name_series = name_series.map(
        lambda x: x.replace("_", " ") if x not in _kaomojis else x
    )
    tag_names = name_series.tolist()

    rating_indexes = list(np.where(dataframe["category"] == 9)[0])
    general_indexes = list(np.where(dataframe["category"] == 0)[0])
    character_indexes = list(np.where(dataframe["category"] == 4)[0])
    return tag_names, rating_indexes, general_indexes, character_indexes


_kaomojis = [
    "0_0", "(o)_(o)", "+_+", "+_-", "._.", "<o>_<o>", "<|>_<|>",
    "=_=", ">_<", "3_3", "6_9", ">_o", "@_@", "^_^", "o_o", "u_u", "x_x", "|_|", "||_||",
]


class TaggerService:
    _instance: Optional["TaggerService"] = None
    _models: Dict[str, rt.InferenceSession] = {}
    _tags: Dict[str, List[str]] = {}
    _general_indexes: Dict[str, List[int]] = {}
    _character_indexes: Dict[str, List[int]] = {}
    _target_size: Dict[str, int] = {}

    def __new__(cls) -> "TaggerService":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        logger.info("Initializing TaggerService")

    def _download_model_files(self, model_repo: str) -> tuple:
        csv_path = huggingface_hub.hf_hub_download(
            model_repo,
            LABEL_FILENAME,
            token=get_config().HF_TOKEN if hasattr(get_config(), 'HF_TOKEN') else None,
        )
        model_path = huggingface_hub.hf_hub_download(
            model_repo,
            MODEL_FILENAME,
            token=get_config().HF_TOKEN if hasattr(get_config(), 'HF_TOKEN') else None,
        )
        return csv_path, model_path

    def load_model(self, model_name: str) -> None:
        if model_name in self._models:
            return

        logger.info(f"Loading model: {model_name}")
        try:
            csv_path, model_path = self._download_model_files(model_name)

            tags_df = pd.read_csv(csv_path)
            tag_names, _, general_indexes, character_indexes = load_labels(tags_df)

            self._tags[model_name] = tag_names
            self._general_indexes[model_name] = general_indexes
            self._character_indexes[model_name] = character_indexes

            session = rt.InferenceSession(model_path, providers=['CUDAExecutionProvider', 'CPUExecutionProvider'])
            _, height, width, _ = session.get_inputs()[0].shape
            self._target_size[model_name] = height

            self._models[model_name] = session
            logger.info(f"Model loaded: {model_name}")

        except Exception as e:
            logger.error(f"Failed to load model {model_name}: {e}")
            raise

    def get_available_models(self) -> List[str]:
        return get_config().AVAILABLE_MODELS

    def is_model_available(self, model_name: str) -> bool:
        return model_name in get_config().AVAILABLE_MODELS

    def _prepare_image(self, image: Image.Image, target_size: int) -> np.ndarray:
        if image.mode == "RGBA":
            canvas = Image.new("RGBA", image.size, (255, 255, 255, 255))
            canvas.alpha_composite(image)
            image = canvas.convert("RGB")
        elif image.mode != "RGB":
            image = image.convert("RGB")

        image_shape = image.size
        max_dim = max(image_shape)
        pad_left = (max_dim - image_shape[0]) // 2
        pad_top = (max_dim - image_shape[1]) // 2

        padded_image = Image.new("RGB", (max_dim, max_dim), (255, 255, 255))
        padded_image.paste(image, (pad_left, pad_top))

        if max_dim != target_size:
            padded_image = padded_image.resize(
                (target_size, target_size),
                Image.BICUBIC,
            )

        image_array = np.asarray(padded_image, dtype=np.float32)
        image_array = image_array[:, :, ::-1]

        return np.expand_dims(image_array, axis=0)

    def tag_image(
        self, image: Image.Image, model_name: str, threshold: float = 0.35
    ) -> tuple[List[Tag], int]:
        if model_name not in self._models:
            self.load_model(model_name)

        session = self._models[model_name]
        tag_names = self._tags[model_name]
        general_indexes = self._general_indexes[model_name]
        character_indexes = self._character_indexes[model_name]
        target_size = self._target_size[model_name]

        start_time = time.perf_counter()

        image_array = self._prepare_image(image, target_size)

        input_name = session.get_inputs()[0].name
        label_name = session.get_outputs()[0].name
        preds = session.run([label_name], {input_name: image_array})[0]

        all_probs = preds[0].astype(float)

        tags = []
        for idx in general_indexes:
            prob = all_probs[idx]
            if prob >= threshold:
                tags.append(Tag(name=tag_names[idx], confidence=round(prob, 4)))

        for idx in character_indexes:
            prob = all_probs[idx]
            if prob >= threshold:
                tags.append(Tag(name=tag_names[idx], confidence=round(prob, 4)))

        tags.sort(key=lambda t: t.confidence, reverse=True)
        elapsed_ms = int((time.perf_counter() - start_time) * 1000)

        return tags, elapsed_ms


def get_tagger_service() -> TaggerService:
    return TaggerService()