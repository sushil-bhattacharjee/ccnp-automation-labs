"""Connect to NetBox once; every script imports nb from here.

NETBOX_URL   e.g. http://localhost:9400   (NetBox in your lab workstation)
NETBOX_TOKEN your API token (NetBox: your user, top right > API Tokens)
"""
import os
import sys

import pynetbox
import yaml

URL = os.environ.get("NETBOX_URL", "http://localhost:9400")
TOKEN = os.environ.get("NETBOX_TOKEN")
if not TOKEN:
    sys.exit("set NETBOX_TOKEN first:  read -rsp 'NetBox token: ' NETBOX_TOKEN && export NETBOX_TOKEN")

nb = pynetbox.api(URL, token=TOKEN)          # one object for the whole API: nb.dcim, nb.ipam, nb.extras, nb.plugins


def intended(path="cat8Kv72.yaml"):
    """The intended state, from the YAML file next to the scripts."""
    with open(path) as f:
        return yaml.safe_load(f)


def get_or_create(endpoint, lookup, **extra):
    """Return the object that matches lookup, or create it (so a script can run twice)."""
    obj = endpoint.get(**lookup)
    if obj:
        return obj, False
    return endpoint.create(**lookup, **extra), True


def slug(text):
    return text.lower().replace(" ", "-").replace("_", "-")
