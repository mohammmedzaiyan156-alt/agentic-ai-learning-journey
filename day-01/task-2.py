import ollama 
print("Welcome to my AI assitance") 
while True:
    question = input("Type your question: ")
    if question == "exit":
        break
    print(question)

    print("Processing...")
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )
    print(response)
    print(response["message"]["content"])
