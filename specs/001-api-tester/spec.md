# Feature Specification: OpenRouter API Tester

**Feature Branch**: `001-api-tester`  
**Created**: 2026-05-01  
**Status**: Draft  
**Input**: User description: "a python based cli program to test openrouter api, apikey can be stored in env file"

## User Scenarios & Testing

### User Story 1 - Send Request (Priority: P1)

As a developer, I want to send a message to OpenRouter API and see the response so I can verify connectivity.

**Why this priority**: Core functionality of the tool.

**Independent Test**: Run CLI with a prompt and verify the response text from the model is displayed.

**Acceptance Scenarios**:

1. **Given** a valid API key in `.env`, **When** I run `python main.py "What is the meaning of life?"`, **Then** I should see the model's response in the terminal.
2. **Given** no API key, **When** I run the tool, **Then** I should see a clear error message about missing configuration.

---

### User Story 2 - Model Configuration (Priority: P2)

As a user, I want to specify which model to use so I can test different LLMs.

**Why this priority**: Essential for testing the variety of models OpenRouter provides.

**Independent Test**: Pass a model name via argument and verify it's sent in the JSON payload.

**Acceptance Scenarios**:

1. **Given** a model name `openai/gpt-4`, **When** I run the tool with `--model openai/gpt-4`, **Then** the request should be directed to that model.

## Requirements

### Functional Requirements

- **FR-001**: System MUST load `OPENROUTER_API_KEY` from a `.env` file.
- **FR-002**: System MUST send a POST request to `https://openrouter.ai/api/v1/chat/completions`.
- **FR-003**: System MUST include correct headers (Authorization, Content-Type).
- **FR-004**: System MUST format the request body as per OpenRouter API specification.
- **FR-005**: System MUST print the response content to `stdout`.
- **FR-006**: System MUST handle network and API errors and print them to `stderr`.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Successful chat completion within 10 seconds (p95).
- **SC-002**: Zero API keys leaked in logs or output.
