# Exercise 1: an MCP server that gives an AI network information from inventory.json
import json                                            # read the inventory
from fastmcp import ____                               # TODO: the server class

mcp = FastMCP("inventory")                             # the server's name
DEVICES = json.load(open("inventory.json"))            # the source of truth (in real life: NetBox, a CMDB)


@mcp.____                                              # TODO: make the function a tool
def list_devices(site: str = "") -> list[dict]:
    """List the network devices, optionally only those of one site (SYD, MEL)."""
    return [d for d in DEVICES if not site or d["site"] == site]


@mcp.tool
def get_device(name: str) -> dict:
    """____"""                                         # TODO: one line the AI reads to choose this tool
    for d in DEVICES:
        if d["name"].lower() == name.lower():          # cat8kv71 and cat8Kv71 are the same device
            return d
    raise ValueError(f"no device {name!r}")            # the AI sees this message


if __name__ == "__main__":
    mcp.____(show_banner=False)                        # TODO: start the server (stdio)
