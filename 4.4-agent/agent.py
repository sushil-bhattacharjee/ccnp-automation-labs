# agent.py: an AI agent. The LLM picks MCP tools, the agent runs them (asking you first for changes),
# feeds the results back, and repeats until the LLM has the answer.
import asyncio                                         # the MCP client is async
import json                                            # tool results go back as text
import os                                              # read environment variables
from fastmcp import Client                             # pip install fastmcp: the MCP client
from llm import ask, PROVIDER, MODEL                   # our one function for every LLM

CML_ENV = {k: os.environ[k] for k in ("CML_URL", "CML_USERNAME", "CML_PASSWORD") if k in os.environ}
SERVERS = {   # MCP_SERVER=ours: cml_mcp.py (5 tools) · MCP_SERVER=public: the cml-mcp package (52 tools)
    "ours": {"command": "python3", "args": ["cml_mcp.py"], "env": CML_ENV},
    "public": {"command": "uvx", "args": ["cml-mcp"], "env": {**CML_ENV, "CML_VERIFY_SSL": "false"}},
}
SERVER = {"mcpServers": {"cml": SERVERS[os.environ.get("MCP_SERVER", "ours")]}}
CHANGES = ("start", "stop", "wipe", "delete", "create", "add", "configure", "modify", "send_cli_config")   # need a yes
MAX_STEPS = 6                                          # never loop for ever


def needs_ok(tool_name):                               # does this tool change anything?
    return any(word in tool_name for word in CHANGES)


async def main(goal):
    async with Client(SERVER) as mcp:                  # starts the MCP server and connects to it
        tools = [{"name": t.name, "description": t.description or "", "parameters": t.input_schema}
                 for t in await mcp.list_tools()]      # the MCP tools, described for the LLM
        print(f"agent ({PROVIDER} / {MODEL}) with {len(tools)} tools")
        history = [{"role": "system", "content": "You manage a Cisco Modeling Labs (CML) server with the tools given. "
                                                  "Use tools to find facts; do not guess. Answer briefly."},
                   {"role": "user", "content": goal}]
        for step in range(1, MAX_STEPS + 1):
            reply = ask(history, tools)                # 1. the LLM thinks: answer, or ask for tools
            history.append(reply["message"])
            if not reply["tool_calls"]:                # no tool wanted: this is the final answer
                print("answer:", reply["text"])
                return
            for call in reply["tool_calls"]:           # 2. act: run each tool the LLM asked for
                print(f"step {step}: {call['name']}({call['args']})")
                if needs_ok(call["name"]) and input("  this changes the lab, run it? [y/N] ").lower() != "y":
                    result = "the user said no: do not do this"   # the LLM is told, and must cope
                else:
                    r = await mcp.call_tool(call["name"], call["args"], raise_on_error=False)
                    result = "\n".join(getattr(c, "text", "") for c in r.content)   # MCP returns content blocks
                print("  ->", result[:200])
                history.append({"role": "tool", "tool_call_id": call["id"], "content": result})   # 3. observe
        print("stopped: too many steps")


if __name__ == "__main__":
    asyncio.run(main(input("goal> ")))                 # e.g. "Is the lab 2.4-ospf-test running? If not, start it."
