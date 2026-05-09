# Data Model: WaifuDiffusion Image Tagger API

## Request Schemas

### SingleImageRequest

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `image` | binary | Yes | Image file (JPEG, PNG, WebP) |
| `model` | string | No | Model identifier (defaults to first available) |
| `threshold` | float | No | Confidence threshold 0-1 (default: 0.35) |

### BatchImageRequest

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `images` | array[binary] | Yes | Array of image files (max 10) |
| `model` | string | No | Model identifier for all images |
| `threshold` | float | No | Confidence threshold 0-1 (default: 0.35) |

## Response Schemas

### TaggingResponse

| Field | Type | Description |
|-------|------|-------------|
| `model` | string | Model used for tagging |
| `tags` | array[Tag] | Array of detected tags |
| `processing_time_ms` | integer | Time taken to process (milliseconds) |

### Tag

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Tag name (e.g., "1girl", "blue_hair") |
| `confidence` | float | Confidence score 0-1 |

### BatchTaggingResponse

| Field | Type | Description |
|-------|------|-------------|
| `results` | array[TaggingResult] | Results for each image |
| `total_time_ms` | integer | Total batch processing time |

### TaggingResult

| Field | Type | Description |
|-------|------|-------------|
| `index` | integer | Original image index (0-based) |
| `tags` | array[Tag] | Tags for this image |
| `error` | string | Error message if processing failed |

### ModelInfo

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Model identifier |
| `name` | string | Human-readable name |
| `tag_count` | integer | Number of tags |
| `version` | string | Model version |

### ErrorResponse

| Field | Type | Description |
|-------|------|-------------|
| `error` | string | Error type |
| `message` | string | Human-readable error message |
| `details` | object | Additional error context (optional) |

## Entity Relationships

```
APIRequest
    ├── SingleImageRequest
    │   └── image: binary
    └── BatchImageRequest
        └── images: array[binary]

APIResponse
    ├── TaggingResponse
    │   └── tags: array[Tag]
    ├── BatchTaggingResponse
    │   └── results: array[TaggingResult>
    ├── ModelListResponse
    │   └── models: array[ModelInfo]
    └── ErrorResponse
```

## Validation Rules

| Field | Rule |
|-------|------|
| `image` | Max size: 10MB, formats: JPEG/PNG/WebP |
| `threshold` | Range: 0.0 - 1.0 |
| `images` | Max count: 10 per batch |
| `model` | Must exist in available models list |