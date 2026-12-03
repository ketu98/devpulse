## What this demonstrates

This POC demonstrates persistent and contextual memory patterns in AI agents using Python. It shows how an agent can store, retrieve, and update memory based on interactions, enabling contextual recall across sessions.

## How it works

The agent uses a dictionary to store memory entries with timestamps and context. Each interaction updates the memory, and retrieval filters results by relevance using keyword matching. Memory is persisted via JSON files, ensuring state survives restarts.

## How to run

1. Save the script as `agent_memory.py`.
2. Run: `python agent_memory.py`
3. Follow prompts to interact with the agent.

## Things to try

- Add a "forget" command to remove specific entries.
- Implement a memory decay rule (e.g., remove entries older than 10 minutes).
- Introduce a retrieval filter by user intent or topic.
- Extend memory to store structured data (e.g., user profiles, session logs).
