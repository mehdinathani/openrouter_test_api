# Tasks: OpenRouter API Tester

**Input**: Design documents from `specs/001-api-tester/`
**Prerequisites**: plan.md, spec.md

**Tests**: Pytest with mocking.

## Phase 1: Setup

- [X] T001 Create project structure: `src/api/`, `src/cli/`, `tests/unit/`, `tests/integration/`
- [X] T002 [P] Configure `.gitignore` to exclude `.env`, `__pycache__`, and `.pytest_cache`
- [X] T003 [P] Update `pyproject.toml` with dependencies: `httpx`, `python-dotenv`, `click`, `pytest`

---

## Phase 2: Foundational

- [X] T004 Implement configuration loader in `src/config.py` (load `.dotenv`, validate `OPENROUTER_API_KEY`)
- [X] T005 [P] Define data models for request and response in `src/models.py`

---

## Phase 3: User Story 1 - Send Request (Priority: P1) 🎯 MVP

**Goal**: Send a basic message to OpenRouter and print response.

**Independent Test**: `python src/cli/main.py "Hello"` returns a valid response.

- [X] T006 [P] [US1] Create unit test for OpenRouter client with mocked response in `tests/unit/test_client.py`
- [X] T007 [US1] Implement OpenRouter client in `src/api/client.py` (POST request to `/chat/completions`)
- [X] T008 [US1] Implement basic Click CLI in `src/cli/main.py`
- [X] T009 [US1] Connect CLI to client and print response content to stdout
- [X] T010 [US1] Add basic error handling for 4xx/5xx responses in client

**Checkpoint**: User Story 1 functional (MVP).

---

## Phase 4: User Story 2 - Model Configuration (Priority: P2)

**Goal**: Allow specifying model via CLI argument.

**Independent Test**: `python src/cli/main.py "Hello" --model "google/palm-2-chat-bison"` sends palm model.

- [X] T011 [P] [US2] Add unit test for model parameter passing in `tests/unit/test_client.py`
- [X] T012 [US2] Update `src/cli/main.py` to accept `--model` option (default: `openai/gpt-3.5-turbo`)
- [X] T013 [US2] Pass model parameter from CLI to Client and include in API request body

---

## Phase 5: Polish & Cross-Cutting Concerns

- [X] T014 [P] Add integration test for end-to-end CLI flow in `tests/integration/test_cli.py`
- [X] T015 Improve error messages for missing API keys or invalid model names
- [X] T016 [P] Update `README.md` with usage instructions and setup steps

---

## Dependencies & Execution Order

1. **Setup (Phase 1)** -> Foundational (Phase 2)
2. **Foundational (Phase 2)** -> User Story 1 (Phase 3)
3. **User Story 1 (Phase 3)** -> User Story 2 (Phase 4)
4. **All Stories** -> Polish (Phase 5)

## Parallel Opportunities

- T002 and T003 (Setup)
- T005 (Foundational) can run alongside T004.
- T006 (Tests) can be written while T007 (Implementation) is planned.
- T011 and T014 (Testing) can run in parallel.

## Implementation Strategy

1. **MVP**: Complete Phase 1-3. This delivers the core utility.
2. **Expansion**: Complete Phase 4 for model flexibility.
3. **Refinement**: Complete Phase 5 for production readiness.
