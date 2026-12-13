document_id: str = "doc_1"
similarity_score: float = 0.85
threshold: float = 0.7
is_processed: bool = True

authorized_ids: set[str] = {"doc_1", "doc_3"}


if document_id in authorized_ids and is_processed and similarity_score >= threshold:
    print("Document accepted!")
else:
    print("Document rejected!")

age: int = 20
if age >= 18:
    print("You are an adult!")
    print("You can vote!")

"""
These are falsy values in python
None
False
0
0.0
""
[]
{}
set()
"""

# Shorthand if there is only one condition to execute
if similarity_score > threshold:
    print("Document accepted!")
