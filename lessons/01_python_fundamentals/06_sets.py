# Set is used to store multiple items in single variable
# Set is unordered, immutable and no duplicate values and no indexing

documents_ids: list[str] = ["doc_4", "doc_3", "doc_4doc_2"]

# Remove duplicate items
unique_id = set(documents_ids)
print(unique_id)

# Add element from set
unique_id.add("doc_1")

# Remove element from set safely
unique_id.discard("doc_2")
