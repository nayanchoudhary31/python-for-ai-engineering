from .models import Chunk


def chunk_text(
    document_id: str,
    text: str,
    chunk_size: int = 5,
    overlap: int = 2,
) -> list[Chunk]:
    # TODO: Implement validation
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap should be positive and greater than chunksize")
    # TODO: Split text into words
    words = text.split()
    # TODO: Calculate step size
    step_size = chunk_size - overlap
    # TODO: Initialize chunks collection
    chunk_list: list[Chunk] = []
    # TODO: Iterate and create chunks
    for start in range(0, len(words), step_size):
        end = start + chunk_size
        chunk_word = words[start:end]
        chunk: Chunk = {
            "id": f"{document_id}_chunk_{len(chunk_list) + 1}",
            "document_id": document_id,
            "text": " ".join(chunk_word),
            "word_count": len(chunk_word),
        }

        chunk_list.append(chunk)
        if end >= len(words):
            break
    return chunk_list
