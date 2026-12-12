# List are ordered, mutable and allow duplicate values

chunks: list[str] = [
    "Employess can work remotely.",
    "The company provides 24 paid leaves.",
    "Contact HR for more information.",
]

# Access the element from the list
print(chunks[0])  # first element
print(chunks[-1])  # last element

# Add a new element to the list
chunks.append("Office hours are flexible.")

# Update the element from the list
chunks[0] = "Employees can work from home."

# Remove an element from the list
chunks.remove("Contact HR for more information.")

# Total chunks
print(f"Total Chunks: {len(chunks)}")

# First two chunks
print(chunks[:2])

# Check existence of a chunk in list
print("The company provides 24 paid leaves." in chunks)
