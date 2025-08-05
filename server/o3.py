import openai

API_KEY_PATH = "/Users/sheshouzuorain/Documents/JT_linking/xiyu_api.txt"

# Read API key from file
with open(API_KEY_PATH, "r") as f:
    api_key = f.read().strip()

# Set API key
openai.api_key = api_key

# Create a chat completion request
completion = openai.ChatCompletion.create(
    model="o3-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Write a haiku about recursion in programming."}
    ]
)

# Print response
print(completion["choices"][0]["message"]["content"])

