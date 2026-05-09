# WaifuDiffusion Image Tagger

REST API service and web interface for tagging images using WaifuDiffusion models.

## Features

- **REST API** - FastAPI endpoints for programmatic access
- **Web Interface** - Gradio UI for interactive tagging
- **MCP Server** - Model Context Protocol server for AI integration
- **Multiple Models** - Support for 10 WaifuDiffusion models (v2 and v3 series)
- **Batch Processing** - Process up to 10 images in a single request
- **In-Memory Processing** - Images are processed without writing to disk

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### REST API Server

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

### Web Interface

```bash
python -m src.web
```

Opens at http://localhost:7860

### MCP Server

```bash
python -m src.mcp_server
```

Available MCP tools:
- `tag_image` - Tag a single image
- `get_available_models` - List available models
- `batch_tag_images` - Process multiple images

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/tag` | POST | Tag single image |
| `/tag/batch` | POST | Tag multiple images (max 10) |
| `/models` | GET | List available models |
| `/health` | GET | Health check |

### API Example

```python
import requests

with open("image.jpg", "rb") as f:
    response = requests.post(
        "http://localhost:8000/tag",
        files={"file": f},
        data={"model": "SmilingWolf/wd-vit-tagger-v3", "threshold": 0.35}
    )
print(response.json())
```

### Response Format

```json
{
  "model": "SmilingWolf/wd-vit-tagger-v3",
  "tags": [
    {"name": "1girl", "confidence": 0.98},
    {"name": "blue_hair", "confidence": 0.95}
  ],
  "processing_time_ms": 1250
}
```

## Available Models

### Dataset v3 series
- `wd-swinv2-tagger-v3` - SWIN v2 architecture
- `wd-convnext-tagger-v3` - ConvNeXt architecture
- `wd-vit-tagger-v3` - Vision Transformer (default)
- `wd-vit-large-tagger-v3` - Large ViT
- `wd-eva02-large-tagger-v3` - EVA02 Large

### Dataset v2 series
- `wd-v1-4-moat-tagger-v2` - Moat architecture
- `wd-v1-4-swinv2-tagger-v2` - SWIN v2
- `wd-v1-4-convnext-tagger-v2` - ConvNeXt
- `wd-v1-4-convnextv2-tagger-v2` - ConvNeXt v2
- `wd-v1-4-vit-tagger-v2` - Vision Transformer

## Configuration

Environment variables:
- `HF_TOKEN` - HuggingFace token for private models
- `LOG_LEVEL` - Logging level (default: INFO)