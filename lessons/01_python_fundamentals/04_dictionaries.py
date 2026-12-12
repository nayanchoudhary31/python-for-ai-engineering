# Dictionaries store values in key:value pair
# Collection which is ordered, mutable and do not allow duplicate values

documents = {
    "id": 101,
    "name": "company_policy.pdf",
    "total_pages": 25,
    "is_processed": False,
}

# Access values in dictionary
print(documents["name"])
print(documents.get("total_pages"))

# Missing key with default value
print(documents.get("author", "Unknown"))

# Update Value
documents["is_processed"] = True

# Add new key
documents["chunk_count"] = 15

# Remove key
documents.pop("total_pages")

# Inspect dictionary
print(documents.keys())
print(documents.values())
print(documents.items())

print(documents)
