# AI automation for camera support

**Mohammed Zaiyan K** · Computer Science at SRM IST · [LinkedIn](https://www.linkedin.com/in/mohammed-zaiyan-518b21302/)

I built a Python prototype that turns a camera complaint into a structured support ticket. A local language model interprets the message, and Python applies rules to suggest the next action.

**[View the latest code](day-03/task-10.py)** · [Try five sample requests](day-03/README.md) · [Explore the chat assistant](day-01/task-4.py)

## How it works

For a message like *“My camera won't turn on,”* Qwen can identify a fault report, summarise the issue and flag whether a technician may be needed. The program displays the recommendation and can log a ticket locally. It does not contact a technician.

```mermaid
flowchart TD
  A[Customer message] --> B[Qwen via Ollama]
  B --> C[Parse JSON and check required fields]
  C -->|Missing fields or invalid JSON| D[Ask for another input]
  C -->|Fields present| E[Apply Python support rules]
  E --> F[Display suggested action]
  E -->|Eligible tickets| G[Append to CSV]
```

## Run the prototype

Install Python and start Ollama. From the repository root, run

```sh
ollama pull qwen2.5:3b
python -m pip install ollama
python day-03/task-10.py
```

Use fictional customer messages. Tickets are stored in `support_tickets.csv` in the working directory. Type `exit` to quit.

## Project history

| Stage | What I built | Source |
| --- | --- | --- |
| [01 · Local chat](day-01/README.md) | Streaming responses and session memory | [Python](day-01/task-4.py) |
| [02 · Support tickets](day-02/README.md) | JSON output, priority rules and CSV logging | [Python](day-02/task-9.py) |
| [03 · Intent classification](day-03/README.md) | Five request categories and missing-field checks | [Python](day-03/task-10.py) |

## Next steps

I’m working toward reliable ticket creation. The next checks are strict JSON field validation, tests for unrelated messages and handling file-write errors. [See the current limitations](day-03/README.md#engineering-decisions-and-limits).
