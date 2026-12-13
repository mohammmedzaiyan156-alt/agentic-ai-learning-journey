# Day 02 | AI-Powered Camera Support

**Objective:** Transform a general conversational assistant into a domain-specific support interface that produces machine-readable complaint classifications and recovers from common failures.

**Status:** Completed — five of five planned exercises completed.

| Exercise | Engineering concept |
|---|---|
| [task-5.py](task-5.py) | System prompts, domain restrictions and conversational streaming |
| [task-6.py](task-6.py) | Structured JSON output and complaint classification |
| [task-7.py](task-7.py) | Exception handling and failed-request history rollback |
| [task-8.py](task-8.py) | Rule-based decision engine |
| [task-9.py](task-9.py) | Persistent CSV tickets, timestamps and ticket IDs |

## Architecture

```mermaid
flowchart TD
 A[Customer complaint] --> B[System prompt and conversation history]
 B --> C[Local Qwen model via Ollama]
 C --> D[Accumulate streamed JSON]
 D --> E[Parse and extract fields]
 E --> F[Rule-based support decision]
 F -->|Valid complaint| I[Append ticket to CSV]
 I --> H
 F -->|Unrelated or invalid priority| H
 C -->|Connection error| G[Rollback failed request]
 E -->|Invalid JSON or missing key| G
 G --> A
 H[Store assistant response]
 H --> A
```

## Run the latest implementation

Install Python and Ollama. From this directory:

```bash
ollama pull qwen2.5:3b
python -m pip install -r requirements.txt
python task-9.py
```

Use `py` on Windows if needed. Type `exit` to quit.

## Lessons learned

- Define domain-specific behavior through system prompts.
- Request JSON output and convert it into Python data.
- Extract complaint details, priority and technician requirements.
- Recover from selected connection, parsing and missing-field errors.
- Remove failed requests from session history before retrying.

## Current limitations

JSON mode does not enforce the exact schema. Object and field-type validation, allowed priority values, atomic output and additional Ollama API exception handling remain future improvements. The scripts retain the original exercise logic and have been reviewed, but not independently executed against Ollama during publication.

## Final implementation

Tickets are appended to support_tickets.csv with a single header, timestamp and random ticket ID. Unrelated questions and invalid priorities are excluded. During review, redundant Action: prefixes were removed from stored action values to fix the exclusion condition. File-write errors, strict schema validation and collision checking remain future improvements.

No real technician dispatch or external action is implemented yet.
