# API Endpoints: WaifuDiffusion Image Tagger API

## Base URL

```
http://localhost:8000
```

## Authentication

No authentication for v1 (service deployed in controlled environments).

## Endpoints

### POST /tag

Tag a single image.

**Request**

- Content-Type: `multipart/form-data`
- Body:
  - `file`: Image file (JPEG, PNG, WebP)
  - `model` (optional): Model identifier string
  - `threshold` (optional): Float 0-1, default 0.35

**Response 200**

```json
{
  "model": "wd-v1-4-tags",
  "tags": [
    {"name": "1girl", "confidence": 0.98},
    {"name": "blue_hair", "confidence": 0.95},
    {"name": "long_hair", "confidence": 0.92}
  ],
  "processing_time_ms": 1250
}
```

**Response 400** - Invalid image format

```json
{
  "error": "INVALID_FORMAT",
  "message": "Unsupported image format. Supported: JPEG, PNG, WebP",
  "details": {"provided": "gif"}
}
```

**Response 422** - Validation error

```json
{
  "error": "VALIDATION_ERROR",
  "message": "Image file is required"
}
```

**Response 404** - Unknown model

```json
{
  "error": "MODEL_NOT_FOUND",
  "message": "Model 'unknown-model' not available",
  "details": {"available_models": ["wd-v1-4-tags", "wd-v1-4-swinv2-tagger-v2"]}
}
```

**Response 408** - Processing timeout

```json
{
  "error": "TIMEOUT",
  "message": "Image processing exceeded timeout threshold",
  "details": {"timeout_seconds": 30}
}
```

---

### POST /tag/batch

Tag multiple images (max 10).

**Request**

- Content-Type: `multipart/form-data`
- Body:
  - `files`: Multiple image files
  - `model` (optional): Model identifier string
  - `threshold` (optional): Float 0-1, default 0.35

**Response 200**

```json
{
  "results": [
    {
      "index": 0,
      "tags": [
        {"name": "1girl", "confidence": 0.98}
      ]
    },
    {
      "index": 1,
      "tags": [],
      "error": null
    }
  ],
  "total_time_ms": 3500
}
```

**Response 400** - Batch limit exceeded

```json
{
  "error": "BATCH_LIMIT_EXCEEDED",
  "message": "Maximum 10 images per batch",
  "details": {"provided": 15, "max": 10}
}
```

---

### GET /models

List available tagger models.

**Response 200**

```json
{
  "models": [
    {
      "id": "wd-v1-4-tags",
      "name": "Waifu Diffusion v1.4 Tags",
      "tag_count": 75,
      "version": "1.4"
    },
    {
      "id": "wd-v1-4-swinv2-tagger-v2",
      "name": "Waifu Diffusion v1.4 SWIN v2",
      "tag_count": 75,
      "version": "2"
    }
  ]
}
```

---

### GET /health

Health check endpoint.

**Response 200**

```json
{
  "status": "healthy",
  "models_loaded": true,
  "gpu_available": true
}
```

---

## Rate Limits

No rate limits for v1.

## Error Codes

| Code | Description |
|------|-------------|
| INVALID_FORMAT | Unsupported image format |
| VALIDATION_ERROR | Missing required fields |
| MODEL_NOT_FOUND | Requested model not available |
| TIMEOUT | Processing exceeded timeout |
| BATCH_LIMIT_EXCEEDED | Too many images in batch |
| PROCESSING_ERROR | Internal processing failure |