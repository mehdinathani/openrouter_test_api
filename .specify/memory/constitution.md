<!--
SYNC IMPACT REPORT
Version change: [TEMPLATE] -> 1.0.0
List of modified principles:
  - [PRINCIPLE_1_NAME] -> I. Python Idiomatic Excellence
  - [PRINCIPLE_2_NAME] -> II. Security-First Architecture
  - [PRINCIPLE_3_NAME] -> III. CLI Usability
  - [PRINCIPLE_4_NAME] -> IV. Spec-Driven Development (NON-NEGOTIABLE)
  - [PRINCIPLE_5_NAME] -> V. Comprehensive Testing
  - [PRINCIPLE_6_NAME] -> VI. Minimal & Focused
Added sections:
  - Technology Stack
  - Development Workflow
Removed sections:
  - None
Templates requiring updates:
  - .specify/templates/plan-template.md (✅ updated/verified)
  - .specify/templates/spec-template.md (✅ updated/verified)
  - .specify/templates/tasks-template.md (✅ updated/verified)
Follow-up TODOs:
  - None
-->

# OpenRouter API Tester Constitution

## Core Principles

### I. Python Idiomatic Excellence
All code MUST follow PEP 8 guidelines and modern Python 3.10+ standards. Use type hints for all function signatures. Prefer the standard library where appropriate, but leverage well-established packages like `httpx` or `requests` for robust networking.

### II. Security-First Architecture
Sensitive data, specifically API keys, MUST NEVER be hardcoded or committed to version control. All secrets MUST be managed via environment variables. The application SHOULD support loading these from a `.env` file using `python-dotenv`.

### III. CLI Usability
The program is a CLI-first utility. It MUST follow standard Unix conventions: `stdout` for successful data, `stderr` for errors/logs. It SHOULD provide both human-readable summaries and machine-readable (JSON) outputs to facilitate pipe-based workflows.

### IV. Spec-Driven Development (NON-NEGOTIABLE)
Every feature implementation MUST follow the Spec-Kit Plus lifecycle: Research -> Specification -> Implementation Plan -> Task List -> Implementation. No code changes should occur without a corresponding task and PHR.

### V. Comprehensive Testing
Functionality MUST be verified using `pytest`. Testing MUST cover success paths, edge cases (e.g., empty responses), and error states (e.g., 401 Unauthorized, 429 Rate Limited). Use mocking for external API calls in unit tests.

### VI. Minimal & Focused
Adhere to the YAGNI principle. Implement only the functionality explicitly requested in the specifications. Maintain a clean, modular structure that avoids over-engineering.

## Technology Stack

- **Language**: Python 3.10+
- **HTTP Client**: `httpx` (preferred for async support) or `requests`.
- **CLI Framework**: `click` or `argparse`.
- **Config Management**: `python-dotenv`.
- **Testing**: `pytest`.

## Development Workflow

1. **Research**: Map API endpoints and constraints.
2. **Spec**: Define user stories and success criteria.
3. **Plan**: Design the technical architecture and structure.
4. **Tasks**: Break down into testable units.
5. **Implement**: Red-Green-Refactor with PHR recording for every step.

## Governance

This constitution is the supreme authority for the project's technical and architectural direction. All contributions must comply with these principles.

**Amendments**:
- MAJOR bump: Removal or redefinition of a core principle.
- MINOR bump: Addition of new principles or significant technology stack changes.
- PATCH bump: Clarifications and formatting.

**Compliance**:
Every Architectural Decision Record (ADR) and implementation plan must include a "Constitution Check" to ensure alignment.

**Version**: 1.0.0 | **Ratified**: 2026-05-01 | **Last Amended**: 2026-05-01
