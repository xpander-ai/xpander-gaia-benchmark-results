# Agent Tools

Sanitized summary of the capabilities available to the benchmark agent. This file lists capability categories only — no credentials, endpoints, task traces, or internal runtime paths.

## Workspace and code execution

- Sandboxed shell execution
- Filesystem read/write/edit/search
- Python and command-line data processing
- Structured local analysis with SQLite
- File sharing for generated artifacts when needed

## Web, retrieval, and documents

- Web search
- HTTP/page retrieval
- OCR and document parsing for images, scans, PDFs, and other file inputs
- **Lightcone by Tzafon** (`tzafon.northstar-cua-fast-1.6`) for rendered pages, interactive flows, video playback, and visual inspection

## Agent workflow

- Plan creation and progress tracking
- Per-task execution state
- Final-answer extraction

## Models

- Primary model: Anthropic Claude Opus 4.7
- Fallback model: OpenAI GPT-5.5 Pro with high reasoning effort
