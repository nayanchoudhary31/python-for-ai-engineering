from .chunker import chunk_text
from .models import (
    ProcessedDocument,
    ProcessingResult,
    RawDocument,
)
from .text_processor import (
    clean_text,
    count_words,
    normalize_document_name,
    normalize_tags,
)
from .validators import is_valid_document


def process_document(
    document: RawDocument,
    chunk_size: int = 5,
    overlap: int = 2,
) -> ProcessedDocument | None:

    if not is_valid_document(document):
        return None

    normalized_name = normalize_document_name(document["name"])
    cleaned_text = clean_text(document["text"])
    normalized_tags = normalize_tags(document["tags"])

    chunk_list = chunk_text(
        document_id=document["id"],
        text=cleaned_text,
        chunk_size=chunk_size,
        overlap=overlap,
    )

    word_count = count_words(cleaned_text)
    chunk_count = len(chunk_list)

    processed_doc: ProcessedDocument = {
        "id": document["id"],
        "name": normalized_name,
        "cleaned_text": cleaned_text,
        "word_count": word_count,
        "chunk_count": chunk_count,
        "tags": normalized_tags,
        "chunks": chunk_list,
    }

    return processed_doc


def process_documents(
    documents: list[RawDocument],
    chunk_size: int = 5,
    overlap: int = 2,
) -> ProcessingResult:
    processed_documents: list[ProcessedDocument] = []
    rejected_ids: list[str] = []
    for doc in documents:
        process_doc = process_document(
            document=doc, chunk_size=chunk_size, overlap=overlap
        )
        if process_doc is None:
            rejected_ids.append(doc["id"])
            continue
        processed_documents.append(process_doc)
    total_documents = len(documents)
    processed_count = len(processed_documents)
    rejected_count = len(rejected_ids)
    total_chunks = sum(doc["chunk_count"] for doc in processed_documents)

    unique_tags: set[str] = set()

    for doc in processed_documents:
        for tag in doc["tags"]:
            unique_tags.add(tag)

    result: ProcessingResult = {
        "total_documents": total_documents,
        "processed_count": processed_count,
        "rejected_count": rejected_count,
        "total_chunks": total_chunks,
        "unique_tags": sorted(unique_tags),
        "documents": processed_documents,
        "rejected_ids": rejected_ids,
    }

    return result
