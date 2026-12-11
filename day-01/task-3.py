import ollama
print("Hi iam Your AI assistant")
history = [] 
while True:
    question = input("Ask me anything: ")
    if question == "exit":
        break
    history.append({
        "role": "user",
        "content":question
    })
    response = ollama.chat(
        model = "qwen2.5:3b",
        messages=history
    )
    answer = (response["message"]["content"])
    history.append({
            "role": "assistant",
            "content": answer
        })
    print(answer)
