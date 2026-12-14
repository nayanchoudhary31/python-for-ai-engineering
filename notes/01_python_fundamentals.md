# Python Fundamentals

## 1.1 Variables and Data Types

- Python is dynamically typed.
- Type hints are not enforced at runtime.
- Python uses snake_case naming convention.
- Primitive types: str, int, float, bool, None.
- Union types: str | None.
- F-strings are used for string interpolation.
- type() returns the runtime type of an object.

### AI Use Cases
- Model configuration
- Token limits
- Temperature settings
- Document metadata
- Retrieval configuration

## 1.2 Strings and Text Processing

- Strings are immutable.
- Triple quotes support multiline strings.
- strip(): Remove outer whitespace.
- split(): Split text into a list.
- join(): Combine strings.
- replace(): Replace matching substrings.
- len(): Return character count.
- in: Check substring existence.
- text[start:end]: String slicing.
- The end index is exclusive.

### Text Normalization

cleaned_text = " ".join(raw_text.split())

### AI Use Cases

- Prompt construction
- Document cleaning
- Text normalization
- Document previews
- Text chunking

## 1.3 Python Collections

### List
- Ordered and mutable collection.
- Allows duplicate elements.
- Methods: append, extend, insert, remove, pop.
- AI use: document chunks, messages, embeddings.

### Dictionary
- Mutable key-value collection.
- Unique, hashable keys.
- Methods: get, keys, values, items, pop.
- AI use: metadata, API responses, configurations.

### Tuple
- Ordered and immutable collection.
- Supports unpacking.
- AI use: search results and fixed records.

### Set
- Mutable collection of unique, hashable elements.
- No guaranteed ordering or indexing.
- Intersection: &
- Union: |
- Difference: -
- AI use: deduplication and membership checking.

### Important
- List mutation methods generally return None.
- Missing dictionary keys raise KeyError.
- get() provides safe dictionary access.
- Empty set: set(), not {}.
- Nested collections represent structured AI data.

## 1.4 Conditions and Loops

### Conditions
- if, elif, else for decision making.
- Logical operators: and, or, not.
- Python uses indentation instead of braces.
- Empty collections are falsy.

### Loops
- for: Iterate over collections.
- while: Repeat while a condition is true.
- enumerate(): Access index and value.
- range(start, stop, step): Integer sequence.
- range stop value is exclusive.

### Loop Control
- break: Terminate the entire loop.
- continue: Skip the current iteration.

### AI Use Cases
- Document authorization checks.
- Similarity threshold filtering.
- Text chunking.
- Search result ranking.
- Context selection.
- Bounded API retries.

### Interview Concepts
- break vs continue.
- for vs while.
- enumerate vs range.
- Truthy and falsy values.
- Short-circuit evaluation.

## 1.5 Functions and Type Hints

### Functions
- def: Define a reusable function.
- Parameters: Variables in function definitions.
- Arguments: Values passed during function calls.
- return: Send a result back to the caller.
- Functions without a return value return None.

### Arguments
- Positional arguments depend on order.
- Keyword arguments use parameter names.
- Default arguments provide fallback values.
- Avoid mutable default arguments.

### Type Hints
- def clean_text(text: str) -> str:
- list[str]: List of strings.
- str | None: Optional string.
- TypedDict: Typed dictionary structure.
- Type hints do not enforce runtime validation.

### Scope
- Local variables belong to a function.
- Global variables belong to module scope.
- Prefer explicit parameters over global dependencies.

### AI Use Cases
- Document cleaning
- Chunk generation
- Similarity filtering
- Authorization checks
- Reusable retrieval pipelines
- Independent unit testing

## 1.6 Python Comprehensions

### List Comprehension
- Transformation:
  [expression for item in items]
- Filtering:
  [item for item in items if condition]
- Transformation with filtering:
  [expression for item in items if condition]

### Dictionary Comprehension
- {key: value for item in items}
- Duplicate keys overwrite previous values.

### Set Comprehension
- {expression for item in items}
- Automatically removes duplicates.

### Conditional Transformation
- [a if condition else b for item in items]
- Preserves collection length.

### Important
- Comprehensions create new collections.
- Filtering uses positive inclusion conditions.
- Nested objects are not automatically deep copied.
- Prefer normal loops for complex logic.
- Comprehensions do not support break.

### AI Use Cases
- Document filtering
- Metadata transformation
- Similarity score processing
- Document lookup dictionaries
- Unique tags and IDs
- RAG context preparation