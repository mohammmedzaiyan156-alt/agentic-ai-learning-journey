import ollama 
print("Welcome to my AI Assitance")
question = input("ask me anything")
response=ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role":"user",
            "content":question
        }
    ]
)
print("Processing...")
print(response["message"]["content"])
