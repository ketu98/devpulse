# Model Context Protocol for AI Applications

Model Context Protocol (MCP) is a client-server protocol for exposing tools, resources and prompts. This sample uses the official Python SDK to start a local stdio MCP server, initialize a session, discover a typed tool and call it. The server only exposes addition and has no broad tool permissions. MCP is not an arbitrary JSON structure for passing user metadata.

## Run

From this directory, with Python 3.12:

```bash
python -m pip install -r requirements.txt
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
