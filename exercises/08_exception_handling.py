import json

from python_for_ai_engineering.document_engine.models import RawDocument
from python_for_ai_engineering.document_engine.pipeline import process_documents

documents: list[RawDocument] = [
    {
        "id": "doc_1",
        "name": "policy.pdf",
        "text": "Python is useful for building AI applications",
        "tags": ["Python", "AI"],
    },
    {
        "id": "doc_2",
        "name": "empty.txt",
        "text": "   ",
        "tags": [],
    },
    {
        "id": "doc_3",
        "name": "image.png",
        "text": "Sample text",
        "tags": [],
    },
    {
        "id": "",
        "name": "invalid.md",
        "text": "Sample document",
        "tags": [],
    },
    {
        "id": "doc_5",
        "name": "rag.md",
        "text": "RAG retrieves relevant context before generating answers",
        "tags": ["RAG"],
    },
]

# TODO: Call process_documents()
result = process_documents(documents)

# TODO: Print formatted JSON output

print(json.dumps(result, indent=2))
