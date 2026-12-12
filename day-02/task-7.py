import ollama
import json

print("Welcome to camera support assistance")
history = [
    {
        "role": "system",
        "content": (
            "You are a professional camera support assistant. "
            "Only answer camera-related questions. "
            "Politely decline unrelated questions. "
            "Keep responses short and professional. "
            "Always return a JSON object with exactly these keys: "
            "issue, priority, technician_required. "
            "Priority must be Low, Medium or High. "
            "technician_required must be a boolean. "
            "For unrelated questions, set issue to 'Unrelated question', "
            "priority to 'Low' and technician_required to false."
        )
    }
]
while True:
    question = input("How may I assist you: ")
    if question == "exit":
        break
    history.append({
        "role": "user",
        "content": question
    })
    try:
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=history,
            stream=True,
            format="json"
        )

        answer = ""
        for chunk in response:
            text = chunk["message"]["content"]
            answer += text

    except ConnectionError:
        print("Unable to connect to Ollama.")
        history.pop()
        continue
    print("Raw AI response:", answer)
    try:
        data = json.loads(answer)
    except json.JSONDecodeError:
        print("Invalid AI response. Please try again.")
        history.pop()
        continue
    try:
        print("Issue:", data["issue"])
        print("Priority:", data["priority"])
        print("Technician required:", data["technician_required"])
    except KeyError as e:
        print("Required field is missing.", e)
        history.pop()
        continue
    history.append({
        "role": "assistant",
        "content": answer
    })
    print()