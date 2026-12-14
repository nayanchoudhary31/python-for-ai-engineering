from typing import TypedDict


class Document(TypedDict):
    id: str
    name: str
    score: float
    processed: bool
    tags: list[str]


documents: list[Document] = [
    {
        "id": "doc_1",
        "name": "company_policy.pdf",
        "score": 0.92,
        "processed": True,
        "tags": ["hr", "policy"],
    },
    {
        "id": "doc_2",
        "name": "leave_policy.pdf",
        "score": 0.85,
        "processed": True,
        "tags": ["hr", "leave"],
    },
    {
        "id": "doc_3",
        "name": "security_policy.pdf",
        "score": 0.45,
        "processed": True,
        "tags": ["security", "policy"],
    },
    {
        "id": "doc_4",
        "name": "remote_work.pdf",
        "score": 0.78,
        "processed": False,
        "tags": ["hr", "remote"],
    },
]

authorized_ids = {"doc_1", "doc_3", "doc_4"}
threshold = 0.7

doc_names: list[str] = [doc["name"] for doc in documents]
doc_ids: list[str] = [doc["id"] for doc in documents]
processed_docs: list[Document] = [doc for doc in documents if doc["processed"]]
relevant_docs: list[Document] = [doc for doc in documents if doc["score"] >= threshold]
filtered_docs: list[Document] = [
    doc
    for doc in documents
    if doc["id"] in authorized_ids and doc["score"] >= threshold and doc["processed"]
]
similarity_score_per: list[float] = [doc["score"] * 100 for doc in documents]

docs_ids_to_name: dict[str, str] = {doc["id"]: doc["name"] for doc in documents}
docs_id_to_score: dict[str, float] = {doc["id"]: doc["score"] for doc in documents}

tags: list[str] = [tag for doc in documents for tag in doc["tags"]]
unique_tags = set(tags)

labels: list[str] = [
    "Relevant" if doc["score"] >= threshold else "Irrelevant" for doc in documents
]
print(labels)
