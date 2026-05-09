# Implementation Plan: WaifuDiffusion Image Tagger API

**Branch**: `001-waifudiffusion-tagger-api` | **Date**: 2026-05-09 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-waifudiffusion-tagger-api/spec.md`

## Summary

REST API service built with FastAPI that accepts image uploads, processes them using WaifuDiffusion tagger models to generate tags, and returns results as JSON. Images are processed in-memory only with no disk persistence. Supports model selection and batch processing.

## Technical Context

**Language/Version**: Python 3.10+  
**Primary Dependencies**: FastAPI, uvicorn, transformers (WaifuDiffusion), PIL/Pillow  
**Storage**: None - images processed in-memory only (FR-012)  
**Testing**: pytest, pytest-asyncio  
**Target Platform**: Linux server with GPU support  
**Project Type**: Web API service  
**Performance Goals**: Single image <10s, batch up to 10 images processed in parallel  
**Constraints**: GPU memory limits, configurable timeout thresholds  
**Scale/Scope**: Single service, designed for integration with other programs via API

## Constitution Check

*Note: Project constitution not yet configured (template placeholder). Proceeding with standard practices.*

- [PASS] FR-011: FastAPI as web framework ✓
- [PASS] FR-012: In-memory image processing (no disk storage) ✓

## Project Structure

### Documentation (this feature)

```text
specs/001-waifudiffusion-tagger-api/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
├── api-endpoints.md     # API contract documentation
└── tasks.md             # Phase 2 output (via /speckit.tasks)
```

### Source Code

```text
src/
├── main.py              # FastAPI application entry point
├── routes/
│   └── tagging.py       # Tagging endpoints
├── services/
│   └── tagger.py        # WaifuDiffusion model integration
├── models/
│   └── schemas.py       # Pydantic request/response models
├── core/
│   └── config.py        # Configuration management
└── utils/
    └── image_utils.py   # Image validation/processing

tests/
├── unit/
│   └── test_tagger.py   # Unit tests for tagger service
├── integration/
│   └── test_api.py      # API integration tests
└── fixtures/
    └── sample_images.py # Test fixtures

requirements.txt
README.md
```

**Structure Decision**: Single Python project with FastAPI backend. Modular structure separating routes, services, and models for maintainability.

## Phase 0: Research

### Research Tasks

1. **WaifuDiffusion Tagger Models**: Research available WaifuDiffusion tagger models on HuggingFace (e.g., SmilingWolf/wd-v1-4-tags, SmilingWolf/wd-v1-4-swinv2-tagger-v2). Integration patterns with transformers library.

2. **FastAPI Image Handling**: Best practices for handling file uploads with FastAPI, streaming large images, memory management.

3. **In-Memory Processing Patterns**: Python patterns for processing images without disk I/O, handling memory efficiently with PIL.

### Findings → research.md

Research consolidated in `research.md` file.

## Phase 1: Design

### Data Model → data-model.md

Pydantic models for:
- `ImageTaggingRequest`: single image request with optional model selection
- `BatchTaggingRequest`: multiple images request
- `TaggingResponse`: response with tags array
- `BatchTaggingResponse`: batch results
- `ModelInfo`: available model metadata

### API Contracts → contracts/

- POST `/tag` - Single image tagging
- POST `/tag/batch` - Batch image tagging  
- GET `/models` - List available models
- GET `/health` - Health check endpoint

### Quickstart → quickstart.md

Basic usage examples for API consumers.

---

*Plan created via /speckit.plan command*