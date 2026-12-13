documents = [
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

similarity_threshold = 0.7
max_results = 2

accepted_documents = []

# Print total number of documents
print(f"Total available documents: {len(documents)}")
# Iterate through for loop
for doc in documents:
    # Skip if unauthorized id
    if doc["id"] not in authorized_ids:
        continue
    # Skip if document is not processed
    if not doc["processed"]:
        continue
    # Skip if score is less than threshold
    if doc["score"] < similarity_threshold:
        continue
    # Append to the accepted document
    accepted_documents.append(doc)
    # Check if max result
    if len(accepted_documents) == max_results:
        break


for index, doc in enumerate(accepted_documents, start=1):
    print(f"{index}. {doc['name']} - Score: {doc['score']}")

print(f"\nTotal accepted documents: {len(accepted_documents)}")
