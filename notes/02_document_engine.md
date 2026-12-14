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

## Word-Based Chunking

### Concepts
- Chunk size: Maximum words per chunk.
- Overlap: Shared words between adjacent chunks.
- Step size = chunk_size - overlap.

### Algorithm
1. Validate configuration.
2. Split text into words.
3. Calculate step size.
4. Iterate using range().
5. Extract words using slicing.
6. Join words into chunk text.
7. Create chunk metadata.
8. Stop when document end is reached.

### Edge Cases
- Empty text returns an empty list.
- Short text produces one chunk.
- Chunk size must be positive.
- Overlap must be >= 0 and < chunk size.
- Avoid redundant trailing chunks.

### Limitations
- Words are not LLM tokens.
- Fixed-size chunks can break sentences.
- Overlap increases duplicate content.