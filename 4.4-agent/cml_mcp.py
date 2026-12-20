# cml_mcp.py: a small MCP server (FastMCP) that gives an AI five CML tools.
# Run by the agent (stdio). Needs CML_URL, CML_USERNAME, CML_PASSWORD.
import os                                              # read environment variables
import requests                                        # call the CML REST API (2.4)
import urllib3                                         # only to hide one warning
from fastmcp import FastMCP                            # pip install fastmcp

urllib3.disable_warnings()                             # CML: self-signed certificate
CML = os.environ["CML_URL"]                            # e.g. https://192.168.1.50
mcp = FastMCP("cml")                                   # the server's name


def session():                                         # log in to CML, return a session that carries the token
    s = requests.Session()
    s.verify = os.environ.get("CA_BUNDLE", False)      # a CA file, or False for the lab's self-signed certificate
    login = {"username": os.environ["CML_USERNAME"], "password": os.environ["CML_PASSWORD"]}
    r = s.post(f"{CML}/api/v0/authenticate", json=login, timeout=10)
    r.raise_for_status()
    s.headers["Authorization"] = f"Bearer {r.json()}"
    return s


def lab_id(s, title):                                  # the AI talks in titles, the API needs IDs
    for i in s.get(f"{CML}/api/v0/labs", timeout=10).json():
        if s.get(f"{CML}/api/v0/labs/{i}", timeout=10).json()["lab_title"] == title:
            return i
    raise ValueError(f"no lab titled {title!r}")       # the AI sees this text and can try again


@mcp.tool                                              # the docstring is what the AI reads to choose a tool
def list_labs() -> list[dict]:
    """List every CML lab with its title, state and number of nodes."""
    s = session()
    labs = []
    for i in s.get(f"{CML}/api/v0/labs", timeout=10).json():
        lab = s.get(f"{CML}/api/v0/labs/{i}", timeout=10).json()
        labs.append({"title": lab["lab_title"], "state": lab["state"], "nodes": lab["node_count"]})
    return labs


@mcp.tool
def get_nodes(lab_title: str) -> list[dict]:
    """List the nodes of one lab: name, type and state (BOOTED, STOPPED...)."""
    s = session()
    nodes = s.get(f"{CML}/api/v0/labs/{lab_id(s, lab_title)}/nodes", params={"data": "true"}, timeout=10).json()
    return [{"name": n["label"], "type": n["node_definition"], "state": n["state"]} for n in nodes]


@mcp.tool
def start_lab(lab_title: str) -> str:
    """Start every node of a lab. This CHANGES the lab."""
    s = session()
    s.put(f"{CML}/api/v0/labs/{lab_id(s, lab_title)}/start", timeout=30).raise_for_status()
    return f"{lab_title}: start requested"


@mcp.tool
def stop_lab(lab_title: str) -> str:
    """Stop every node of a lab. This CHANGES the lab."""
    s = session()
    s.put(f"{CML}/api/v0/labs/{lab_id(s, lab_title)}/stop", timeout=30).raise_for_status()
    return f"{lab_title}: stop requested"


@mcp.tool
def is_converged(lab_title: str) -> bool:
    """True when every node of the lab has finished booting."""
    s = session()
    return s.get(f"{CML}/api/v0/labs/{lab_id(s, lab_title)}/check_if_converged", timeout=10).json()


if __name__ == "__main__":
    mcp.run(show_banner=False)                         # stdio: the agent starts this script and talks over stdin/stdout
