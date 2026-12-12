documents = [
    {
        "id": "doc_1",
        "name": "company_policy.pdf",
        "processed": False,
        "tags": ["hr", "policy"],
    },
    {
        "id": "doc_2",
        "name": "leave_policy.pdf",
        "processed": True,
        "tags": ["hr", "leave"],
    },
]

retrieved_ids = ["doc_1", "doc_2", "doc_1", "doc_3"]

authorized_ids = {"doc_1", "doc_3"}

search_result = ("doc_1", 0.92)

# Print total number of documents
print(f"Initial total documents: {len(documents)}")

# Print name of the first documents
print(f"First document: {documents[0]['name']}")

# Update the documents
documents[0]["processed"] = True
print(f"Processed : {documents[0]['processed']}")

# Add chunks with value for first documents
documents[0]["chunk_count"] = 15
print(f"Chunk count: {documents[0]['chunk_count']}")

# Get author and set to unknow from first document
author = documents[0].get("author", "Unknown")
print(f"Author: {author}")

# Add new document with doc id and name
documents.append(
    {"id": "doc_3", "name": "security_policy.pdf", "processed": False, "tags": []}
)

print(f"Updated total documents: {len(documents)}")

# Add security to first document tags
documents[0]["tags"].append("security")
print(f"Updated tags: {documents[0]['tags']}")

# Remove duplicate id from retrieved id
unique_retrieved_id = set(retrieved_ids)
print(f"Unique retrieved Ids: {unique_retrieved_id}")

#
authorized_retrieved_ids = unique_retrieved_id & authorized_ids

print(f"Authorized retrieved IDs: {authorized_retrieved_ids}")

# Unpack from tuple and print
chunk_id, similarity_score = search_result
print(f"Chunk ID: {chunk_id}")
print(f"Similarity score: {similarity_score}")
