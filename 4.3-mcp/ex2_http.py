# Exercise 2: run the inventory server over HTTP instead of stdio, so other machines (and several agents) can use it
from ex1_inventory_mcp import mcp                      # your server from Exercise 1 (import, do not copy)

if __name__ == "__main__":
    mcp.run(transport="____", host="127.0.0.1", port=____, show_banner=False)   # TODO: transport "http", port 8000
