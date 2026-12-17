import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("server.py"))])
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert "add" in [tool.name for tool in tools.tools]
            result = await session.call_tool("add", {"a": 2, "b": 3})
            assert not result.isError
            assert (result.structuredContent or {}).get("result") == 5 or result.content[0].text == "5"
    print("PASS: initialized MCP session, discovered and called tool")

asyncio.run(main())
