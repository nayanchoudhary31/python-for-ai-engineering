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