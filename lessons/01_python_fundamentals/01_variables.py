# LLM Configuration

model_name: str = "gemini"
temperature: float = 0.3
max_tokens: int = 1024
streaming: bool = True
api_key: str | None = None

print(f"Using model: {model_name}")
print(f"Temperature: {temperature}")
print(f"Max Tokens: {max_tokens}")
print(f"Streaming: {streaming}")
print(f"API Configured: {api_key}")

# Types of the variables
print(type(model_name))
print(type(temperature))
print(type(max_tokens))
print(type(streaming))
print(type(api_key))
