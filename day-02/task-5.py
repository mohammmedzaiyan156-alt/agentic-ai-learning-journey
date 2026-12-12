import ollama
print("Welcome to the AI assistance")
history = [
    {
        "role": "system",
        "content": (
            "You are a professional camera support assistant. "
            "Help customers with camera-related issues. "
            "Only answer questions related to cameras. "
            "If the question is unrelated to cameras, "
            "politely decline to answer. "
            "Keep your responses short and professional."
        )
    }
]
while True:
    question = input("What Camera issues are you facing: ")
    if question == "exit":
        break
    history.append(
        {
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