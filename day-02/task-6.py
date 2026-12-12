import ollama
import json
print("Welcome to Camera Support\n")
print("How may I help you today")
history = [
    {
        "role": "system",
        "content" : ("You are a camera support Assistant."
                     "Only Camera-related Question should be answered."
                     "If unrelated camera question asked,"
                     "kindly decline it."
                     "Give answer in politely and professionaly"
                     "Return a JSON object containing issue, "
                     "priority (Low, Medium or High), "
                     "and technician_required (boolean)."
                    )
    }
]
while True:
    question = input("How may I assist you today: ")
    if question == "exit":
        break
    history.append({
        "role": "user",
        "content": question
    })
    response = ollama.chat(
        model = "qwen2.5:3b",
        messages = history,
        stream = True,
        format = "json"
    )
    answer = ""
    for chunk in response:
        text = chunk["message"]["content"]
        answer += text
    data = json.loads(answer)
    print("Issue:", data["issue"])
    print("Priority:", data["priority"])
    print("Technician Required:", data["technician_required"])
    history.append({
        "role" : "assistant",
        "content" : answer
    })
    print()