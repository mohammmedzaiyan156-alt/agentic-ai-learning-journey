# Camera support triage with a local language model

A customer writes *“My attendance camera stopped turning on.”* What should the support team do next?

[The Python assistant](task-10.py) asks Qwen 2.5 3B to classify the message. Python reads the JSON, checks for missing fields, and uses priority and technician requirements to suggest an action.

## Try it locally

Start Ollama and run these commands from the repository root with Python installed.

```sh
ollama pull qwen2.5:3b
python -m pip install ollama
python day-03/task-10.py
```

Use fictional examples. The script can append tickets to `support_tickets.csv` in the working directory. Type `exit` to finish.

## Sample classification

Illustrative output for the message above. The model can return different values.

```json
{
  "intent": "fault_report",
  "issue": "Attendance camera will not power on",
  "priority": "Medium",
  "technician_required": true
}
```

## Manual checks

| Try this message | Intended classification |
| --- | --- |
| My camera won't turn on. | `fault_report` |
| How do I change recording quality? | `technical_query` |
| What does a second camera cost? | `sales_query` |
| Hello, is this camera support? | `general` |
| Who invented Python? | `unrelated` |

## Engineering decisions and limits

- The model interprets the text. Python chooses the action. Dispatch is a label only.
- The program prints the intent. The current CSV schema omits it.
- The prompt requests five possible intents. The code still needs strict checks for allowed intents, field types and model responses that are valid JSON but not objects.
- Unrelated requests rely on the model returning the exact issue text `Unrelated question`. A useful next test would check whether alternate wording creates an unwanted ticket.

[Previous iteration](../day-02/README.md) · [Portfolio overview](../README.md)
