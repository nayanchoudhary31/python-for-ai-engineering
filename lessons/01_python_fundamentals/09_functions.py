# Use the def keyword to define a function
# followed by name and parantheses


def clean_text(text: str) -> str:
    return " ".join(text.split())


raw_text = "   Python    for AI Engineering   "

print(f"Result is : {clean_text(raw_text)}")


# greet messages
def greet_function(msg: str):
    print(f"Your message: {msg}")


# calling function
greet_function()


# pass create placeholder as function definitions can not be empty


def my_function():
    pass
