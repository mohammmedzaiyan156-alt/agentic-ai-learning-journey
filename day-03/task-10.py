import ollama
import json
import csv
import uuid
import os
from datetime import datetime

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
            "intent, issue, priority, technician_required. "
            "classify customer messages into five allowed intents technical_query, fault_report, sales_query, unrelated, general"
            "Politely Decline intent when the five allowed intents is not applied"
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
        print("Intent:", data["intent"])
        print("Issue:", data["issue"])
        print("Priority:", data["priority"])
        print("Technician required:", data["technician_required"])
    except KeyError as e:
        print("Required field is missing.", e)
        history.pop()
        continue
    if data["issue"] == "Unrelated question":
            action = "No action required"
    elif data["priority"] == "High":
        if data["technician_required"]:
            action = "Immediate technician dispatch"
        else:
            action = "Urgent remote support"
    
    elif data["priority"] == "Medium":
        if data["technician_required"]:
            action = "Schedule technician visit"
        else:
            action = "Standard remote support"
    
    elif data["priority"] == "Low":
        if data["technician_required"]:
            action = "Routine maintenance"
        else:
            action = "Basic assistance"
    else:
        action = "Invalid priority"
    print("Action:", action)
    if action not in ("No action required", "Invalid priority"):

        ticket_id = "CAM-" + uuid.uuid4().hex[:8].upper()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        filename = "support_tickets.csv"
        new_file = not os.path.exists(filename) or os.path.getsize(filename) == 0

        with open(filename, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if new_file:
                writer.writerow([
                    "Ticket ID", "Timestamp", "Issue",
                    "Priority", "Technician Required", "Action"
                ])

            writer.writerow([
                ticket_id,
                timestamp,
                data["issue"],
                data["priority"],
                data["technician_required"],
                action
            ])
        print("Ticket ID:", ticket_id)
        print("Status: Ticket saved successfully")    
    history.append({
        "role": "assistant",
        "content": answer
    })
    print()
    
    
    
    
    