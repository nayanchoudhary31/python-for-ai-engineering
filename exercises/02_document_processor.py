document_name: str = "   COMPANY_POLICY.PDF   "

raw_text: str = """
    Employees    can work remotely.

    The company provides    24 paid leaves.

    Contact HR for more information.
"""

# Document processing
document_name = document_name.strip().lower()
is_pdf = document_name.endswith(".pdf")

# Text normalization
cleaned_text = " ".join(raw_text.split())

# Text analysis
original_count = len(raw_text)
cleaned_count = len(cleaned_text)
word_count = len(cleaned_text.split())

# Text operations
has_remote = "remote" in cleaned_text.lower()
preview = cleaned_text[:30]
updated_text = cleaned_text.replace("HR", "Human Resources")

# Display results
print(f"Document Name: {document_name}")
print(f"Is PDF: {is_pdf}")
print(f"Cleaned Text: {cleaned_text}")
print(f"Original Character Count: {original_count}")
print(f"Cleaned Character Count: {cleaned_count}")
print(f"Word Count: {word_count}")
print(f"Contains Remote: {has_remote}")
print(f"Document Preview: {preview}")
print(f"Updated Text: {updated_text}")
