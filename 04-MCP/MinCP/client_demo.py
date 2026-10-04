"""Smallest possible MCP client: launch server.py over stdio, list its tools, call one.
   python client_demo.py "parental leave"
"""
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main(query: str) -> None:
    params = StdioServerParameters(command=sys.executable, args=["server.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Tools:", ", ".join(t.name for t in tools.tools))

            result = await session.call_tool("search_docs", {"query": query})
            for block in result.content:
                if block.type == "text":
                    print(block.text)


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "parental leave"))
