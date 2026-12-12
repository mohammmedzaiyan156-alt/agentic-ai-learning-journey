# Day 02 | AI-Powered Camera Support

**Objective:** Transform a general conversational assistant into a domain-specific support interface that produces machine-readable complaint classifications and recovers from common failures.

**Status:** In progress — three of five planned exercises completed.

| Exercise | Engineering concept |
|---|---|
| [task-5.py](task-5.py) | System prompts, domain restrictions and conversational streaming |
| [task-6.py](task-6.py) | Structured JSON output and complaint classification |
| [task-7.py](task-7.py) | Exception handling and failed-request history rollback |

## Architecture

```mermaid
flowchart TD
 A[Customer complaint] --> B[System prompt and conversation history]
 B --> C[Local Qwen model via Ollama]
 C --> D[Accumulate streamed JSON]
 D --> E[Parse and extract fields]
 E --> F[Display issue, priority and technician requirement]
 C -->|Connection error| G[Rollback failed request]
 E -->|Invalid JSON or missing key| G
 G --> A
 F --> H[Store assistant response]
 H --> A
```

## Run the latest implementation

Install Python and Ollama. From this directory:

```bash
ollama pull qwen2.5:3b
python -m pip install -r requirements.txt
python task-7.py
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

## Next steps

- [ ] Rule-based support decisions using AI classifications
- [ ] Integrated customer support automation prototype

No real technician dispatch or external action is implemented yet.
