# Day 01 | Local AI Assistant

**Objective:** Build a conversational CLI assistant from scratch with Python, Ollama and Qwen 2.5 3B.

| Exercise | Engineering concept |
|---|---|
| [main.py](main.py) | First local LLM request and response extraction |
| [task-1.py](task-1.py) | Dynamic user input |
| [task-2.py](task-2.py) | Continuous interaction |
| [task-3.py](task-3.py) | Session-based conversation memory |
| [task-4.py](task-4.py) | Streaming and response accumulation |

## Run the final implementation

Install Python and Ollama. From this directory:

```bash
ollama pull qwen2.5:3b
python -m pip install -r requirements.txt
python task-4.py
```

Use `py` on Windows if needed. Type `exit` to quit.

## Lessons learned

- Extract nested response content from the Ollama API.
- Keep conversation history outside the request loop.
- Store both user and assistant messages with their roles.
- Stream chunks with `end=""` and `flush=True`.
- Accumulate the response before storing it, avoiding duplicate output.

## Current limitations

Memory is temporary and context is bounded by the model configuration. No persistent database, external tools or robust error handling yet. The final corrected script was reviewed but not independently executed against Ollama during publication.

Original exercise logic is retained to demonstrate incremental learning.
