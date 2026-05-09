# Tasks: WaifuDiffusion Image Tagger API

**Input**: Design documents from `/specs/001-waifudiffusion-tagger-api/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/api-endpoints.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create project structure and basic infrastructure

- [x] T001 Create project directory structure per plan.md (src/, tests/, requirements.txt)
- [x] T002 Create requirements.txt with FastAPI, uvicorn, transformers, Pillow, pytest dependencies
- [x] T003 [P] Create .gitignore for Python (__pycache__, .venv, *.pyc)
- [x] T004 [P] Create README.md with basic project description and usage

---

## Phase 2: Foundational (Core Infrastructure)

**Purpose**: Core infrastructure that MUST be complete before ANY user story implementation

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create src/core/config.py with configuration management (model paths, thresholds, timeouts)
- [x] T006 [P] Create src/models/schemas.py with Pydantic models (Tag, TaggingResponse, BatchTaggingResponse, ModelInfo, ErrorResponse)
- [x] T007 [P] Create src/utils/image_utils.py with image validation and in-memory processing functions
- [x] T008 Create src/core/logging.py with request logging infrastructure
- [x] T009 Create src/main.py with FastAPI application initialization and health endpoint

**Checkpoint**: Foundation ready - user story implementation can begin

---

## Phase 3: User Story 1 - Single Image Tagging via API (Priority: P1) MVP

**Goal**: External programs can send images via POST and receive JSON tags

**Independent Test**: Send single image POST to /tag and verify tags array in response

### Implementation for User Story 1

- [x] T010 [P] [US1] Create src/models/schemas.py - extend with SingleImageRequest validation
- [x] T011 [US1] Create src/services/tagger.py with WaifuDiffusion model loading and inference
- [x] T012 [US1] Create src/routes/tagging.py with POST /tag endpoint
- [x] T013 [US1] Implement image format validation (JPEG, PNG, WebP) with PIL
- [x] T014 [US1] Implement in-memory image processing (no disk writes) per FR-012
- [x] T015 [US1] Implement TaggingResponse with model name, tags array, processing_time_ms
- [x] T016 [US1] Add error handling for invalid formats (ErrorResponse INVALID_FORMAT)
- [x] T017 [US1] Add request logging for debugging (FR-007)

**Checkpoint**: At this point, User Story 1 should be fully functional - send image, get tags back

---

## Phase 4: User Story 2 - Model Selection (Priority: P2)

**Goal**: Clients can select which WaifuDiffusion model variant to use

**Independent Test**: Send identical images with different model parameters and verify different tag outputs

### Implementation for User Story 2

- [x] T018 [US2] Extend src/services/tagger.py with multi-model support (wd-v1-4-tags, wd-v1-4-swinv2-tagger-v2, wd-v1-4-convnext-tagger-v2)
- [x] T019 [US2] Create src/routes/models.py with GET /models endpoint listing available models
- [x] T020 [US2] Update POST /tag to accept model parameter and validate against available models
- [x] T021 [US2] Implement default model selection when model not specified (FR-004)
- [x] T022 [US2] Add MODEL_NOT_FOUND error response with available_models list
- [x] T023 [US2] Add model loading status to /health endpoint

**Checkpoint**: At this point, User Stories 1 AND 2 both work - models can be listed and selected

---

## Phase 5: User Story 3 - Batch Image Processing (Priority: P3)

**Goal**: Clients can send multiple images in single request for parallel processing

**Independent Test**: Send batch of 5 images and verify 5 results returned with correct indices

### Implementation for User Story 3

- [x] T024 [P] [US3] Create src/models/schemas.py - add BatchImageRequest and BatchTaggingResponse schemas
- [x] T025 [US3] Update src/routes/tagging.py with POST /tag/batch endpoint
- [x] T026 [US3] Implement parallel image processing for batch (concurrent.futures or asyncio)
- [x] T027 [US3] Implement per-image error handling (partial results for valid images, errors for invalid)
- [x] T028 [US3] Implement batch size validation (max 10 images, BATCH_LIMIT_EXCEEDED error)
- [x] T029 [US3] Add total_time_ms to batch response

**Checkpoint**: All user stories independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements affecting multiple user stories

- [x] T030 [P] Update src/utils/image_utils.py with large image handling (4K resolution)
- [x] T031 [P] Update src/services/tagger.py with timeout handling (FR-009)
- [x] T032 Implement configurable timeout threshold in src/core/config.py
- [x] T033 Add GPU availability check to /health endpoint
- [x] T034 Update quickstart.md with complete usage examples
- [x] T035 Run validation against contracts/api-endpoints.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational completion
- **Polish (Phase 6)**: Depends on all user stories complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - core MVP
- **User Story 2 (P2)**: Can start after Foundational - extends US1 with model selection
- **User Story 3 (P3)**: Can start after Foundational - extends US1 with batch processing

### Within Each User Story

- Models/Schemas before services
- Services before routes/endpoints
- Story complete before moving to next priority

---

## Parallel Opportunities

- T002, T003, T004 can run in parallel
- T005, T006, T007 can run in parallel
- T010, T011 can run in parallel
- T018, T019 can run in parallel
- T024, T025 can run in parallel
- T030, T031 can run in parallel

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test single image tagging independently
5. Deploy/demo if ready

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add User Story 1 → Test → Deploy (MVP!)
3. Add User Story 2 → Test → Deploy
4. Add User Story 3 → Test → Deploy
5. Polish → Final release

---

## Task Summary

| Phase | Tasks | Description |
|-------|-------|-------------|
| Phase 1 | T001-T004 | Setup (4 tasks) |
| Phase 2 | T005-T009 | Foundational (5 tasks) |
| Phase 3 (US1) | T010-T017 | Single Image Tagging (8 tasks) |
| Phase 4 (US2) | T018-T023 | Model Selection (6 tasks) |
| Phase 5 (US3) | T024-T029 | Batch Processing (6 tasks) |
| Phase 6 | T030-T035 | Polish (6 tasks) |
| **Total** | **35 tasks** | |

---

## Notes

- [P] tasks = parallelizable, different files, no dependencies
- [Story] label maps task to specific user story (US1, US2, US3)
- Each user story independently completable and testable
- No disk storage - all image processing in memory (FR-012, FR-013)
- FastAPI framework required (FR-011)