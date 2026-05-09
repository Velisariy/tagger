# WaifuDiffusion Image Tagger API

REST API service for tagging images using WaifuDiffusion models.

## Features

- Single image tagging via POST /tag
- Batch image processing via POST /tag/batch
- Multiple model selection (wd-v1-4-tags, wd-v1-4-swinv2-tagger-v2)
- In-memory processing (no disk storage)
- Health check and model listing endpoints

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

- `POST /tag` - Tag single image
- `POST /tag/batch` - Tag multiple images (max 10)
- `GET /models` - List available models
- `GET /health` - Health check

## Quick Example

```python
import requests

with open("image.jpg", "rb") as f:
    response = requests.post(
        "http://localhost:8000/tag",
        files={"file": f}
    )
print(response.json())
```