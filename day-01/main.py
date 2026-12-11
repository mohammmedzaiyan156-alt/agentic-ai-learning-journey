import ollama
print("Sending request to AI...")
response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "What is an automation tell me in short"
        }
    ],
)
print("Response received!")
print(response)
print(response["message"]["content"])
