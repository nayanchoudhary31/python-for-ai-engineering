from python_for_ai_engineering.document_engine.models import RawDocument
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
