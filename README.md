# Agentic AI Learning Journey

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-black) ![Progress](https://img.shields.io/badge/Day_02-Completed-brightgreen)

A hands-on engineering portfolio by **Mohammed Zaiyan K**, exploring local language models, AI automation and agentic systems through incremental projects.

## Learning log

| Day | Focus | Outcome |
|---|---|---|
| [01](day-01/README.md) | Local LLM integration | Conversational CLI assistant with session memory and streaming |
| [02](day-02/README.md) | Structured AI support | Domain-specific camera support, JSON classification, decision rules and persistent CSV tickets |

## Featured project — Local AI Assistant

Built using Python, Ollama and Qwen 2.5 3B, progressing from a single model request to a continuous conversational interface with temporary memory and real-time response streaming.

```mermaid
flowchart LR
 A[User input] --> B[Conversation history]
 B --> C[Qwen 2.5 via Ollama]
 C --> D[Stream chunks]
 D --> E[Terminal output]
 D --> F[Accumulate reply]
 F --> B
```

[Explore Day 01](day-01/README.md) · [Final implementation](day-01/task-4.py)

## Latest project — AI-Powered Camera Support

A domain-specific support prototype that converts customer complaints into structured issue, priority and technician-requirement fields. Includes recovery from selected errors, rule-based decisions and persistent CSV ticket storage.

[Explore Day 02](day-02/README.md) · [Latest implementation](day-02/task-9.py)

## Quick start

Install Python and Ollama, then run:

```bash
ollama pull qwen2.5:3b
python -m pip install -r day-01/requirements.txt
python day-01/task-4.py
```

On Windows, use `py` if needed. Type `exit` to quit.

## Roadmap

- [x] Local LLM integration, conversation memory and streaming
- [x] System prompts and structured outputs
- [x] Basic exception handling and recovery
- [x] Rule-based support automation and CSV persistence
- [ ] Tool calling and external integrations
- [ ] Retrieval and persistent memory
- [ ] Agent workflows and practical business automation

This is an evolving learning portfolio, not a production-ready autonomous agent.
