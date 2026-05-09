# Research: WaifuDiffusion Image Tagger API

## Research Tasks

### 1. WaifuDiffusion Tagger Models

**Decision**: Use SmilingWolf/wd-v1-4-tags model as primary option.

**Rationale**:
- Well-established tagger models for anime/waifu image classification
- Available on HuggingFace Hub with proper model cards
- Supports various tag categories (character, rating, general, artist)
- Good confidence scores with threshold filtering

**Models Available**:
- `SmilingWolf/wd-v1-4-tags` - Original v1.4 tagger, 75 tags
- `SmilingWolf/wd-v1-4-swinv2-tagger-v2` - SWIN v2 architecture, better accuracy
- `SmilingWolf/wd-v1-4-convnext-tagger-v2` - ConvNeXt variant

**Alternatives Considered**:
- CLIP-based taggers (less specialized for anime content)
- Custom trained models (out of scope for v1)

### 2. FastAPI Image Handling

**Decision**: Use FastAPI's `UploadFile` with streaming.

**Rationale**:
- FastAPI's `File` parameter handles multipart uploads efficiently
- `StreamingResponse` for memory-efficient large image handling
- Built-in validation with Pydantic for request/response schemas

**Implementation Patterns**:
- Use `await file.read()` to load image into memory
- Validate image format with PIL before processing
- Use `io.BytesIO` for in-memory image operations
- Configure maximum upload size (default: 10MB)

### 3. In-Memory Processing

**Decision**: PIL + transformers pipeline with BytesIO streams.

**Rationale**:
- PIL can open images directly from bytes via `Image.open(io.BytesIO(bytes))`
- No need to write temporary files to disk
- transformers `ImageClassificationPipeline` can process PIL Images directly

**Memory Management**:
- Limit concurrent requests to prevent OOM
- Use async/await for non-blocking I/O
- Release image memory after processing (garbage collection)

## Key Technical Decisions

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| Framework | FastAPI | User-specified, async support, OpenAPI docs |
| Image Library | Pillow | Standard for Python image processing |
| ML Framework | transformers + PyTorch | HuggingFace ecosystem for WaifuDiffusion |
| Model | wd-v1-4-tags | Most popular, good community support |
| File Storage | None | User requirement - in-memory only |

## Unknowns Resolved

- **Image formats**: JPEG, PNG, WebP supported by Pillow
- **Tag format**: JSON with name + confidence score
- **Batch limit**: User specified up to 10 images per request
- **Timeout**: Configurable, default 30 seconds per image