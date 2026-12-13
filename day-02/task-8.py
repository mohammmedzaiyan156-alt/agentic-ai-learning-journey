import ollama
import json

print("Welcome to camera AI assistant")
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
    question = input("How may I help you today: ")
    if question == "exit":
        break
    history.append({
        "role": "user",
        "content": question
    })
    try:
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

    except ConnectionError:
        print("Ollama is not connected")
        history.pop()
        continue
    try:
        data = json.loads(answer)
    except json.JSONDecodeError:
        print("Invalid AI response, Try again")
        history.pop()
        continue
    print("Raw AI response",answer)
    try:
        print("Issue:", data["issue"])
        print("Priority", data["priority"])
        print("Technician required:", data["technician_required"])
    except KeyError as e:
        print("Required field missing.", e)
        history.pop()
        continue
    if data["issue"] == "Unrelated question":
        print("Action: No action required")
    elif data["priority"] == "High":
        if data["technician_required"]:
            print("Action: Immediate technician dispatch")
        else:
            print("Action: Urgent remote support")
    elif data["priority"] == "Medium":
        if data["technician_required"]:
            print("Action: Schedule technician visit")
        else:
            print("Action: Standard remote support")
    elif data["priority"] == "Low":
        if data["technician_required"]:
            print("Action: Routine maintenance")
        else:
            print("Action: Basic assistance")
    else:
        print("Action: Invalid priority")
    history.append({
        "role": "assistant",
        "content": answer
    })
    print()
