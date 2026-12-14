# Python for AI Engineering

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![uv](https://img.shields.io/badge/Package_Manager-uv-DE5FE9)
![Ruff](https://img.shields.io/badge/Linter-Ruff-D7FF64)
![Pytest](https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-20%20Passed-brightgreen)
![Status](https://img.shields.io/badge/Status-In_Development-blue)

A hands-on, project-driven repository focused on Python for AI Engineering, backend development, Large Language Model (LLM) integration, and Retrieval-Augmented Generation (RAG).

The repository emphasizes practical implementation, modular architecture, clean code, type safety through static type annotations, automated testing, and production-oriented engineering practices.

## Objectives

- Develop practical Python skills for AI application development.
- Build modular and reusable document processing components.
- Develop backend services using FastAPI and Pydantic.
- Integrate LLMs and embedding models.
- Implement Retrieval-Augmented Generation pipelines.
- Apply software engineering best practices to AI systems.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| uv | Package and environment management |
| Ruff | Linting and code formatting |
| Pytest | Automated testing |
| TypedDict | Structured data contracts |
| Git | Version control |
| FastAPI | Backend API development — planned |
| Pydantic | Runtime data validation — planned |
| Google Gemini | LLM and embedding integration — planned |
| PostgreSQL / pgvector | Vector storage and retrieval — planned |

## Learning Roadmap

### Day 1 — Python Fundamentals

- [x] Variables and data types
- [x] Strings and text processing
- [x] Lists, dictionaries, tuples, and sets
- [x] Conditions and loops
- [x] Functions and type hints
- [x] List, dictionary, and set comprehensions
- [x] Practical AI Document Processing Engine

### Day 2 — Intermediate Python

- [ ] Exception handling and custom exceptions
- [ ] Modules, packages, and imports
- [ ] Object-oriented programming
- [ ] Dataclasses
- [ ] File handling and context managers
- [ ] Iterators and generators
- [ ] Decorators
- [ ] Asynchronous programming
- [ ] Practical AI Document Ingestion Engine

### Day 3 — Python Backend Engineering

- [ ] FastAPI application architecture
- [ ] Pydantic models and validation
- [ ] REST API development
- [ ] Dependency injection
- [ ] Middleware and error handling
- [ ] API testing

### Day 4 — LLM Integration

- [ ] LLM fundamentals
- [ ] Gemini API integration
- [ ] Prompt engineering
- [ ] Structured outputs
- [ ] Embedding generation
- [ ] Token management
- [ ] Error handling and retries

### Day 5 — RAG Fundamentals

- [ ] Document ingestion
- [ ] Chunking strategies
- [ ] Vector embeddings
- [ ] Vector similarity search
- [ ] Context retrieval
- [ ] Grounded answer generation
- [ ] Source citations
- [ ] Basic RAG evaluation

## Repository Structure

```text
python-for-ai-engineering/
├── src/
│   └── python_for_ai_engineering/
│       ├── __init__.py
│       └── document_engine/
│           ├── __init__.py
│           ├── models.py
│           ├── validators.py
│           ├── text_processor.py
│           ├── chunker.py
│           └── pipeline.py
├── lessons/
│   ├── 01_python_fundamentals/
│   ├── 02_intermediate_python/
│   ├── 03_python_backend/
│   ├── 04_llm_integration/
│   └── 05_rag_fundamentals/
├── exercises/
│   ├── 01_document_config.py
│   ├── 02_document_processor.py
│   ├── 03_document_manager.py
│   ├── 04_document_filtering.py
│   ├── 05_reusable_document_filter.py
│   ├── 06_document_comprehensions.py
│   └── 07_document_engine.py
├── tests/
│   ├── test_setup.py
│   └── test_document_engine.py
├── notes/
│   ├── 01_python_fundamentals.md
│   └── 02_document_engine.md
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── README.md
```

## Featured Project — AI Document Processing Engine

A modular document processing engine that prepares raw textual content for downstream AI and RAG workflows.

### Features

- Document metadata and content validation.
- Supported filename extension checks for PDF, TXT, and Markdown.
- Document name and text normalization.
- Word counting and metadata generation.
- Tag normalization and deduplication.
- Configurable word-based chunking with overlap.
- Unique chunk identifier generation within each document.
- Single and batch document processing.
- Invalid document rejection.
- Aggregate processing statistics.
- Structured JSON output.
- Automated unit and pipeline testing.

### Architecture

```mermaid
flowchart TD
    A[Raw Documents] --> B[Batch Processing Pipeline]
    B --> C[Single Document Processing]
    C --> D{Document Validation}
    D -->|Invalid| E[Rejected Document IDs]
    D -->|Valid| F[Text and Metadata Normalization]
    F --> G[Word-Based Chunking]
    G --> H[Processed Documents]
    H --> I[Batch Aggregation]
    E --> I
    I --> J[Structured Processing Result]
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `models.py` | Input and output data contracts |
| `validators.py` | Document eligibility and content validation |
| `text_processor.py` | Text and metadata normalization |
| `chunker.py` | Overlapping chunk generation |
| `pipeline.py` | Processing orchestration and aggregation |

### Chunking Strategy

The engine implements fixed-size word-based chunking with configurable overlap.

```text
Step Size = Chunk Size - Overlap
```

For example:

```text
Input:
Python is useful for building AI applications

Chunk Size: 4
Overlap: 1

Chunk 1: Python is useful for
Chunk 2: for building AI applications
```

The overlapping word preserves context across adjacent chunks while avoiding redundant trailing chunks.

### Usage Example

```python
from python_for_ai_engineering.document_engine.pipeline import (
    process_documents,
)

documents = [
    {
        "id": "doc_1",
        "name": "company_policy.pdf",
        "text": "Employees can work remotely and contact HR for support.",
        "tags": ["HR", "Policy", "hr"],
    }
]

result = process_documents(
    documents=documents,
    chunk_size=5,
    overlap=2,
)

print(result)
```

### Sample Processing Summary

```json
{
  "total_documents": 1,
  "processed_count": 1,
  "rejected_count": 0,
  "total_chunks": 3,
  "unique_tags": ["hr", "policy"],
  "rejected_ids": []
}
```

The complete result also includes processed document metadata and generated chunks.

## Getting Started

### Prerequisites

- Python 3.12 or later
- uv
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/nayanchoudhary31/python-for-ai-engineering.git

cd python-for-ai-engineering
```

Install project dependencies:

```bash
uv sync
```

Verify the Python environment:

```bash
uv run python --version
```

### Run the Document Processing Engine

```bash
uv run python exercises/07_document_engine.py
```

### Run Individual Lessons

```bash
uv run python lessons/01_python_fundamentals/01_variables.py
```

## Testing

The repository uses Pytest to validate reusable business logic, edge cases, and document processing workflows.

Run the complete test suite:

```bash
uv run pytest -v
```

Run document engine tests:

```bash
uv run pytest tests/test_document_engine.py -v
```

Run chunking-specific tests:

```bash
uv run pytest tests/test_document_engine.py -k chunk -v
```

### Current Test Status

| Component | Passed |
|---|---:|
| Environment setup | 1/1 |
| Document validation | 4/4 |
| Text processing | 4/4 |
| Chunking engine | 6/6 |
| Processing pipeline | 5/5 |
| **Total** | **20/20** |

All currently implemented tests pass. Test success does not imply complete code coverage.

## Code Quality

Check linting:

```bash
uv run ruff check .
```

Automatically fix supported linting issues:

```bash
uv run ruff check . --fix
```

Format source code:

```bash
uv run ruff format .
```

Verify formatting:

```bash
uv run ruff format --check .
```

## Engineering Principles

The repository follows practical software engineering principles:

- Separation of concerns.
- Modular and reusable components.
- Explicit function contracts and type annotations.
- Input validation and guard clauses.
- Predictable and deterministic processing.
- Edge-case handling.
- Automated testing.
- Incremental development and version control.
- Readability and maintainability.

## Current Limitations

The document processing engine is an educational foundation for a larger AI ingestion pipeline.

- Processes already extracted textual content.
- Does not currently extract content from binary PDF files.
- Uses word-based rather than token-based chunking.
- Processing is synchronous and in-memory.
- TypedDict does not provide runtime schema validation.
- Persistent storage, embeddings, vector retrieval, and LLM integration are planned for future stages.

## Documentation

Learning notes and implementation references are available in the `notes/` directory.

- [Python Fundamentals](notes/01_python_fundamentals.md)
- [AI Document Processing Engine](notes/02_document_engine.md)

## Future Enhancements

- File-based document ingestion.
- Custom exception hierarchy.
- Asynchronous processing pipelines.
- Runtime schema validation using Pydantic.
- FastAPI-based document processing APIs.
- Gemini LLM and embedding integration.
- PostgreSQL and pgvector integration.
- Retrieval-Augmented Generation workflows.
- Observability and AI evaluation.

## Author

**Nayan Choudhary**

Software Engineer | Backend Engineering | AI Engineering

- [GitHub](https://github.com/nayanchoudhary31)
- [LinkedIn](https://www.linkedin.com/in/iamnayan31/)

---

Building practical AI systems through strong software engineering fundamentals.