import pytest

from python_for_ai_engineering.document_engine.chunker import chunk_text
from python_for_ai_engineering.document_engine.exceptions import EmptyDocumentError
from python_for_ai_engineering.document_engine.models import RawDocument
from python_for_ai_engineering.document_engine.pipeline import (
    process_document,
    process_documents,
)
from python_for_ai_engineering.document_engine.text_processor import (
    clean_text,
    count_words,
    normalize_document_name,
    normalize_tags,
)
from python_for_ai_engineering.document_engine.validators import (
    has_valid_text,
    is_supported_document,
    is_valid_document,
)


def test_supported_document() -> None:
    assert is_supported_document(" POLICY.PDF ")
    assert is_supported_document("notes.txt")
    assert is_supported_document("readme.md")
    assert not is_supported_document("image.png")


def test_valid_text() -> None:
    assert has_valid_text("Python for AI")
    assert not has_valid_text("")
    assert not has_valid_text("   ")


def test_valid_document() -> None:
    doc: RawDocument = {
        "id": "doc_1",
        "name": "policy.pdf",
        "text": "Python for AI",
        "tags": ["hr"],
    }

    assert is_valid_document(doc)


def test_empty_document_id() -> None:
    doc: RawDocument = {
        "id": "   ",
        "name": "policy.pdf",
        "text": "Python for AI",
        "tags": [],
    }

    assert not is_valid_document(doc)


def test_normalize_document_name() -> None:
    assert normalize_document_name(" POLICY.PDF ") == "policy.pdf"


def test_clean_text() -> None:
    assert clean_text(" Python   for\n AI ") == "Python for AI"
    assert clean_text("   ") == ""


def test_count_words() -> None:
    assert count_words("Python for AI") == 3
    assert count_words("Python   for\n AI") == 3
    assert count_words("") == 0


def test_normalize_tags() -> None:
    assert normalize_tags([" HR ", "hr", "Policy", "", "  ", "AI", "ai"]) == [
        "ai",
        "hr",
        "policy",
    ]

    assert normalize_tags([]) == []


def test_chunk_overlap() -> None:
    chunks = chunk_text(
        "doc_1",
        "Python is useful for building AI applications",
        chunk_size=4,
        overlap=1,
    )

    assert len(chunks) == 2

    assert chunks[0]["text"] == "Python is useful for"
    assert chunks[1]["text"] == "for building AI applications"

    assert chunks[0]["word_count"] == 4
    assert chunks[1]["word_count"] == 4

    assert chunks[0]["id"] == "doc_1_chunk_1"
    assert chunks[1]["id"] == "doc_1_chunk_2"


def test_chunk_empty_text() -> None:
    assert chunk_text("doc_1", "") == []
    assert chunk_text("doc_1", "   ") == []


def test_chunk_short_document() -> None:
    chunks = chunk_text(
        "doc_1",
        "Hello AI",
        chunk_size=5,
        overlap=2,
    )

    assert len(chunks) == 1
    assert chunks[0]["text"] == "Hello AI"
    assert chunks[0]["word_count"] == 2


def test_chunk_without_overlap() -> None:
    chunks = chunk_text(
        "doc_1",
        "One two three four five six",
        chunk_size=3,
        overlap=0,
    )

    assert len(chunks) == 2
    assert chunks[0]["text"] == "One two three"
    assert chunks[1]["text"] == "four five six"


def test_invalid_chunk_configuration() -> None:
    with pytest.raises(ValueError):
        chunk_text("doc_1", "Hello AI", 0, 0)

    with pytest.raises(ValueError):
        chunk_text("doc_1", "Hello AI", -1, 0)

    with pytest.raises(ValueError):
        chunk_text("doc_1", "Hello AI", 5, -1)

    with pytest.raises(ValueError):
        chunk_text("doc_1", "Hello AI", 5, 5)

    with pytest.raises(ValueError):
        chunk_text("doc_1", "Hello AI", 5, 6)


def test_no_redundant_chunk() -> None:
    chunks = chunk_text(
        "doc_1",
        "One two three four five",
        chunk_size=5,
        overlap=2,
    )

    assert len(chunks) == 1


def test_process_valid_document() -> None:
    document: RawDocument = {
        "id": "doc_1",
        "name": " POLICY.PDF ",
        "text": " Python   is useful for building AI applications ",
        "tags": ["AI", "ai", "Python", ""],
    }

    result = process_document(
        document,
        chunk_size=4,
        overlap=1,
    )

    assert result is not None
    assert result["id"] == "doc_1"
    assert result["name"] == "policy.pdf"
    assert result["word_count"] == 7
    assert result["chunk_count"] == 2
    assert result["tags"] == ["ai", "python"]
    assert result["cleaned_text"] == ("Python is useful for building AI applications")
    assert len(result["chunks"]) == 2
    assert result["chunks"][0]["document_id"] == "doc_1"


def test_process_invalid_document() -> None:
    document: RawDocument = {
        "id": "doc_1",
        "name": "policy.pdf",
        "text": "   ",
        "tags": ["hr"],
    }

    with pytest.raises(EmptyDocumentError, match="Document text cannot be empty"):
        process_document(document)


def test_process_multiple_documents() -> None:
    documents: list[RawDocument] = [
        {
            "id": "doc_1",
            "name": "policy.pdf",
            "text": "One two three four five six seven",
            "tags": ["HR", "policy"],
        },
        {
            "id": "doc_2",
            "name": "leave.txt",
            "text": "Employees receive paid leaves",
            "tags": ["hr", "Leave"],
        },
        {
            "id": "doc_3",
            "name": "empty.pdf",
            "text": "",
            "tags": ["invalid"],
        },
    ]

    result = process_documents(
        documents,
        chunk_size=4,
        overlap=1,
    )

    assert result["total_documents"] == 3
    assert result["processed_count"] == 2
    assert result["rejected_count"] == 1
    assert result["total_chunks"] == 3
    assert result["rejected_ids"] == ["doc_3"]
    assert result["unique_tags"] == ["hr", "leave", "policy"]
    assert len(result["documents"]) == 2


def test_process_empty_batch() -> None:
    result = process_documents([])

    assert result == {
        "total_documents": 0,
        "processed_count": 0,
        "rejected_count": 0,
        "total_chunks": 0,
        "unique_tags": [],
        "documents": [],
        "rejected_documents":[],
        "rejected_ids": [],
    }


def test_process_all_rejected_documents() -> None:
    documents: list[RawDocument] = [
        {
            "id": "doc_1",
            "name": "image.png",
            "text": "Sample content",
            "tags": ["image"],
        },
        {
            "id": "doc_2",
            "name": "empty.pdf",
            "text": "",
            "tags": ["policy"],
        },
    ]

    result = process_documents(documents)

    assert result["total_documents"] == 2
    assert result["processed_count"] == 0
    assert result["rejected_count"] == 2
    assert result["total_chunks"] == 0
    assert result["unique_tags"] == []
    assert result["documents"] == []
    assert len(result["rejected_documents"]) == 2
    assert [doc["document_id"] for doc in result["rejected_documents"]] == [
        "doc_1",
        "doc_2",
    ]
    assert result["rejected_ids"] == ["doc_1", "doc_2"]
