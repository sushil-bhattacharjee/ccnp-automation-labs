# test_client.py: check an MCP server without any AI: list its tools, call one
import asyncio                                         # the MCP client is async
import os                                              # read environment variables
import sys                                             # the server file from the command line
from fastmcp import Client                             # pip install fastmcp

SERVER = sys.argv[1] if len(sys.argv) > 1 else "cml_mcp.py"   # which server to start
TOOL = sys.argv[2] if len(sys.argv) > 2 else "list_labs"      # which tool to call
ENV = {k: v for k, v in os.environ.items() if k.startswith(("CML_", "CA_BUNDLE"))}   # pass the CML login on


async def main():
    config = {"mcpServers": {"s": {"command": sys.executable, "args": [SERVER], "env": ENV}}}
    async with Client(config) as mcp:                  # start the server (stdio) and connect
        for t in await mcp.list_tools():               # what an AI would see
            print(f"tool {t.name}: {t.description}")
            print(f"     input: {t.input_schema.get('properties', {})}")
        r = await mcp.call_tool(TOOL, {})              # call one tool, as an AI would
        print(f"\ncall {TOOL} ->", r.content[0].text)  # the answer as text


asyncio.run(main())
