import json

from python_for_ai_engineering.document_engine.models import RawDocument
from python_for_ai_engineering.document_engine.pipeline import (
    process_documents,
)

documents: list[RawDocument] = [
    {
        "id": "doc_1",
        "name": " COMPANY_POLICY.PDF ",
        "text": "Employees can work remotely and contact HR for support.",
        "tags": ["HR", "policy", "hr"],
    },
    {
        "id": "doc_2",
        "name": "leave_policy.txt",
        "text": "Employees receive 24 paid leaves every year.",
        "tags": ["HR", "Leave"],
    },
    {
        "id": "doc_3",
        "name": "empty.pdf",
        "text": "   ",
        "tags": ["policy"],
    },
    {
        "id": "doc_4",
        "name": "image.png",
        "text": "Sample image text",
        "tags": ["image"],
    },
]


def main() -> None:
    result = process_documents(
        documents=documents,
        chunk_size=5,
        overlap=2,
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
