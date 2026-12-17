# Model Context Protocol for AI Applications

Model Context Protocol (MCP) is a client-server protocol for exposing tools, resources and prompts. This sample uses the official Python SDK to start a local stdio MCP server, initialize a session, discover a typed tool and call it. The server only exposes addition and has no broad tool permissions. MCP is not an arbitrary JSON structure for passing user metadata.

See the [complete sample and run instructions](sample/). The previous article has been corrected to remove unsupported experimental claims and to match the actual implementation.
