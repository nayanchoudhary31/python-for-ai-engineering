from typing import TypedDict


class RawDocument(TypedDict):
    id: str
    name: str
    text: str
    tags: list[str]


class Chunk(TypedDict):
    id: str
    document_id: str
    text: str
    word_count: int


class ProcessedDocument(TypedDict):
    id: str
    name: str
    cleaned_text: str
    word_count: int
    chunk_count: int
    tags: list[str]
    chunks: list[Chunk]


class RejectedDocument(TypedDict):
    document_id: str
    error_code: str
    message: str


class ProcessingResult(TypedDict):
    total_documents: int
    processed_count: int
    rejected_count: int
    total_chunks: int
    unique_tags: list[str]
    documents: list[ProcessedDocument]
    rejected_documents: list[RejectedDocument]
    rejected_ids: list[str]
