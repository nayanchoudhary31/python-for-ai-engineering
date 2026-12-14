from typing import TypedDict


class Document(TypedDict):
    id: str
    name: str
    score: float
    processed: bool


documents: list[Document] = [
    {
        "id": "doc_1",
        "name": "company_policy.pdf",
        "score": 0.92,
        "processed": True,
    },
    {
        "id": "doc_2",
        "name": "leave_policy.pdf",
        "score": 0.85,
        "processed": True,
    },
    {
        "id": "doc_3",
        "name": "security_policy.pdf",
        "score": 0.45,
        "processed": True,
    },
    {
        "id": "doc_4",
        "name": "employee_handbook.pdf",
        "score": 0.88,
        "processed": False,
    },
    {
        "id": "doc_5",
        "name": "remote_work.pdf",
        "score": 0.78,
        "processed": True,
    },
]

authorized_ids = {"doc_1", "doc_3", "doc_4", "doc_5"}


def is_authorized(doc_id: str, auth_ids: set[str]) -> bool:
    return doc_id in auth_ids


def is_processed(doc: Document) -> bool:
    return doc["processed"]


def is_relevant(
    score: float,
    threshold: float = 0.7,
) -> bool:
    return score >= threshold


def filter_documents(
    documents: list[Document],
    authorized_ids: set[str],
    threshold: float = 0.7,
    max_results: int = 2,
) -> list[Document]:
    accepted_docs: list[Document] = []
    if max_results <= 0:
        return []
    for doc in documents:
        if not is_authorized(doc["id"], authorized_ids):
            continue
        if not is_processed(doc):
            continue
        if not is_relevant(doc["score"], threshold):
            continue

        accepted_docs.append(doc)

        if len(accepted_docs) == max_results:
            break
    return accepted_docs


def display_results(docs: list[Document]) -> None:

    for index, doc in enumerate(docs, start=1):
        print(f"{index}. {doc['name']} - Score: {doc['score']}")

    print(f"\nTotal accepted documents: {len(docs)}")


results = filter_documents(
    documents=documents,
    authorized_ids=authorized_ids,
    threshold=0.7,
    max_results=2,
)

display_results(results)
