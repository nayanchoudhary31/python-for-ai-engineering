document_name: str = "company_policy.pdf"
total_pages: int = 25
chunk_size: int = 512
chunk_overlap: int = 50
similarity_threshold: float = 0.75
is_processed: bool = False
error_message: str | None = None

print(f"Document Name: {document_name}")
print(f"Total Pages: {total_pages}")
print(f"Chunk Size: {chunk_size}")
print(f"Chunk Overlap: {chunk_overlap}")
print(f"Similarity Threshold: {similarity_threshold}")
print(f"Is Processed: {is_processed}")
print(f"Error Message: {error_message}")

total_pages = 30
print(f"Updated Total Pages: {total_pages}")

# Types of the variables
print(type(document_name))
print(type(total_pages))
print(type(chunk_size))
print(type(chunk_overlap))
print(type(similarity_threshold))
print(type(is_processed))
print(type(error_message))
