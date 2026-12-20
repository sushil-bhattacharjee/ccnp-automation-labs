# Exercise 2: run the inventory server over HTTP instead of stdio, so other machines (and several agents) can use it
from ex1_inventory_mcp import mcp            # the server from Exercise 1 (import, do not copy)

if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8000, show_banner=False)   # streamable HTTP on :8000
