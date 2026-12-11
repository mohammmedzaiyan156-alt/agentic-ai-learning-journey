import ollama

print("Welcome to AI assistance")
history = []
while True:
    question = input("Ask me anything: ")
    if question == "exit":
        break
    history.append({
        "role": "user",
        "content": question
    })
    response = ollama.chat(
        model = "qwen2.5:3b",
        messages = history,
        stream = True
    )
    answer = ""
    
    for chunk in response:
        text = chunk["message"]["content"]
        print(text, end="",flush=True)
        answer += text
    
    history.append({
        "role": "assistant",
        "content": answer
    })
    print()
