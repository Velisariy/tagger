# Quickstart: WaifuDiffusion Image Tagger API

## Installation

```bash
pip install -r requirements.txt
```

## Running the Service

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

Or with GPU:

```bash
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 1
```

## API Usage

### Python (requests library)

```python
import requests

# Single image tagging
with open("image.jpg", "rb") as f:
    response = requests.post(
        "http://localhost:8000/tag",
        files={"file": f}
    )

result = response.json()
print(result["tags"])
```

### Python with model selection

```python
import requests

with open("image.jpg", "rb") as f:
    response = requests.post(
        "http://localhost:8000/tag",
        files={"file": f},
        data={"model": "wd-v1-4-swinv2-tagger-v2", "threshold": 0.5}
    )
```

### Batch processing

```python
import requests

files = [
    ("files", open("image1.jpg", "rb")),
    ("files", open("image2.jpg", "rb")),
]

response = requests.post(
    "http://localhost:8000/tag/batch",
    files=files,
    data={"threshold": 0.4}
)

results = response.json()["results"]
```

### curl

```bash
# Single image
curl -X POST http://localhost:8000/tag -F "file=@image.jpg"

# With model selection
curl -X POST http://localhost:8000/tag -F "file=@image.jpg" -F "model=wd-v1-4-tags"

# Batch
curl -X POST http://localhost:8000/tag/batch -F "files=@image1.jpg" -F "files=@image2.jpg"

# List available models
curl http://localhost:8000/models
```

## Checking Service Health

```bash
curl http://localhost:8000/health
```

## Response Format

```json
{
  "model": "wd-v1-4-tags",
  "tags": [
    {"name": "1girl", "confidence": 0.98},
    {"name": "blue_hair", "confidence": 0.95}
  ],
  "processing_time_ms": 1250
}
```

## Default Configuration

| Parameter | Default | Description |
|-----------|---------|-------------|
| model | wd-v1-4-tags | Default tagger model |
| threshold | 0.35 | Minimum confidence to include tag |
| max_batch_size | 10 | Maximum images per batch request |