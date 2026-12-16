import pytest

from python_for_ai_engineering.document_engine.chunker import validate_chunk_config
from python_for_ai_engineering.document_engine.exceptions import (
    EmptyDocumentError,
    InvalidChunkConfigError,
    InvalidDocumentIdError,
    UnsupportedDocumentError,
)
from python_for_ai_engineering.document_engine.models import RawDocument
from python_for_ai_engineering.document_engine.pipeline import (
    process_document,
    process_documents,
)
from python_for_ai_engineering.document_engine.validators import validate_document


def test_empty_document():
    document: RawDocument = {
        "id": "doc_1",
        "name": "policy.pdf",
        "text": "    ",
        "tags": [],
    }

    with pytest.raises(EmptyDocumentError, match="Document text cannot be empty"):
        validate_document(document)


@pytest.mark.parametrize("document_id", ["", "   ", "\n", "\t"])
def test_invalid_document_id(document_id: str):
    document: RawDocument = {
        "id": document_id,
        "name": "policy.pdf",
        "text": "Hello AI",
        "tags": ["AI"],
    }
    with pytest.raises(InvalidDocumentIdError):
        validate_document(document)


@pytest.mark.parametrize("filename", ["image.png", "video.mp4", "data.exe"])
def test_unsupported_document(filename: str):
    document: RawDocument = {
        "id": "doc_1",
        "name": filename,
        "text": "Hello this is test text",
        "tags": ["HR", "AI"],
    }

    with pytest.raises(UnsupportedDocumentError):
        validate_document(document)


def test_valid_document():
    doc: RawDocument = {
        "id": "doc_1",
        "name": "policy.pdf",
        "text": "Hello this is an text test",
        "tags": ["hr", "ai"],
    }

    assert validate_document(doc) is None


@pytest.mark.parametrize(
    ("chunk_size", "overlap"),
    [
        (0, 0),
        (-1, 0),
        (5, -1),
        (5, 5),
        (5, 6),
    ],
)
def test_invalid_chunk_config(chunk_size: int, overlap: int):
    with pytest.raises(InvalidChunkConfigError):
        validate_chunk_config(chunk_size, overlap)


@pytest.mark.parametrize(
    ("chunk_size", "overlap"),
    [
        (5, 2),
        (10, 3),
        (5, 4),
    ],
)
def test_valid_chunk_config(chunk_size: int, overlap: int):
    assert validate_chunk_config(chunk_size, overlap) is None


def test_zero_overlap():
    assert validate_chunk_config(5, 0) is None


def test_process_document_raise_exception():
    document: RawDocument = {
        "id": "doc_1",
        "name": "policy.pdf",
        "text": "",
        "tags": [],
    }

    with pytest.raises(EmptyDocumentError):
        process_document(document)


def test_mixed_document_batch():
    documents: list[RawDocument] = [
        {
            "id": "doc_1",
            "name": "policy.pdf",
            "text": "Hello AI Engineering",
            "tags": ["AI"],
        },
        {
            "id": "doc_2",
            "name": "empty.txt",
            "text": "",
            "tags": [],
        },
        {
            "id": "doc_3",
            "name": "rag.md",
            "text": "Introduction to RAG",
            "tags": ["RAG"],
        },
    ]
    result = process_documents(documents)
    # Verify aggregate statistics
    assert result["total_documents"] == 3
    assert result["processed_count"] == 2
    assert result["rejected_count"] == 1
    assert result["total_chunks"] == 2

    # Verify collections
    assert result["rejected_ids"] == ["doc_2"]
    assert result["unique_tags"] == ["ai", "rag"]

    # Verify collection lengths
    assert len(result["documents"]) == 2
    assert len(result["rejected_documents"]) == 1

    # Verify successfully processed document IDs
    processed_ids = [doc["id"] for doc in result["documents"]]
    assert processed_ids == ["doc_1", "doc_3"]
