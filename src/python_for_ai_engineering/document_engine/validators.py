from .exceptions import (
    EmptyDocumentError,
    InvalidDocumentIdError,
    UnsupportedDocumentError,
)
from .models import RawDocument


def is_supported_document(name: str) -> bool:
    name = name.strip().lower()
    return name.endswith((".pdf", ".md", ".txt"))


def has_valid_text(text: str) -> bool:
    return bool(text.strip())


def is_valid_document(doc: RawDocument) -> bool:
    if not doc["id"].strip():
        return False

    if not is_supported_document(doc["name"]):
        return False

    if not has_valid_text(doc["text"]):
        return False

    return True


def validate_document(document: RawDocument) -> None:
    if not document["id"].strip():
        raise InvalidDocumentIdError("Document ID cannot be empty")

    if not is_supported_document(document["name"]):
        raise UnsupportedDocumentError("Unsupported document type")

    if not has_valid_text(document["text"]):
        raise EmptyDocumentError("Document text cannot be empty")
