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
