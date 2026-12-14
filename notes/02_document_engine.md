# AI Document Processing Engine

## Objective
Prepare raw documents for future RAG ingestion.

## Architecture
Validation → Normalization → Chunking → Metadata

## Concepts Applied
- Variables and type hints
- Strings and text processing
- Lists, dictionaries and sets
- Conditions and loops
- Guard clauses
- Reusable functions
- TypedDict
- Comprehensions
- Modular imports
- Automated testing

## Chunking
- chunk_size: Maximum words per chunk.
- overlap: Shared words between adjacent chunks.
- step = chunk_size - overlap.
- Overlap must be smaller than chunk size.

## Engineering Principles
- Separation of concerns
- Explicit function contracts
- Input validation
- Reusable business logic
- Edge-case handling
- Independent unit testing

## Limitations
- Processes already extracted text.
- Uses word-based chunking.
- No embeddings or LLM integration yet.
- Whitespace normalization may remove structure.