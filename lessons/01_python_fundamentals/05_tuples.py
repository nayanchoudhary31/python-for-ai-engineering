# Tuples store multiple items in single variable
# Tuples are ordered and immutable and allow duplicate values

search_result: tuple[str, float] = ("chunks_101", 0.92)

print(search_result[0])
print(search_result[1])

# Tuple unpacking
chunk_id, similarity_score = search_result
print(f"Chunk Id: {chunk_id}")
print(f"Similarity: {similarity_score}")
