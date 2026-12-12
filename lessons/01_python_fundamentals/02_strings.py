model_name: str = "Gemini"
prompt: str = """
You are an AI assistant.
Answer using the provided context.
Do not invent information.
"""

print(model_name)
print(prompt)
# String methods
raw_text = "    Introduction to Generative AI     "
print(raw_text.strip())  # remove outer space
print(raw_text.lower())  # convert to lower case
print(raw_text.upper())  # convert to upper case
print(len(raw_text))  # char count of the string
print(raw_text.replace("Generative", "Applied"))
print("AI" in raw_text)  # Check existence
print(" GenAI".join(raw_text))  # Join or combine two string

# String is immutable string method do not modify the string
# they return processed string

text: str = " Hello AI "
text.strip()
print(text)  # Original Value

text = text.strip()
print(text)  # Updated Value

# String Slicing extract particular portion of string
# Starting index is included and last index are excluded
# Postive index start from left to right while negative start with right to letft

text = "Generative AI"

print(text[0])  # G
print(text[-1])  # I
print(text[0:10])  # Generative
print(text[:10])  # Generative
print(text[11:])  # AI
print(text[::-1])  # Reverse

raw_text = """
    Generative AI    is transforming
    software development.

    RAG    improves the quality
    of AI-generated responses.
"""

cleaned_text: str = " ".join(raw_text.split())

print(f"Original length: {len(raw_text)}")
print(f"Cleaned length: {len(cleaned_text)}")
print(f"Cleaned text: {cleaned_text}")
