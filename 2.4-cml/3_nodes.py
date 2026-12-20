# Task 3: the nodes of one lab: name, type and state
import os                                              # read environment variables
import requests                                        # HTTP library
import urllib3                                         # only to hide one warning

urllib3.disable_warnings()                             # self-signed certificate: hide the warning
CML = os.environ["CML_URL"]                            # e.g. https://192.168.1.50
LAB = os.environ["LAB_ID"]                             # a lab ID from Task 2

s = requests.Session()                                 # one session for all requests
s.verify = False                                       # self-signed certificate
login = {"username": os.environ["CML_USERNAME"], "password": os.environ["CML_PASSWORD"]}
token = s.post(f"{CML}/api/v0/authenticate", json=login, timeout=10).json()   # log in
s.headers["Authorization"] = f"Bearer {token}"         # use the token from now on

nodes = s.get(f"{CML}/api/v0/labs/{LAB}/nodes",        # the nodes of this lab
              params={"data": "true"},                 # data=true: full details, not just IDs
              timeout=10).json()
for n in nodes:                                        # one line per node
    print(f'{n["label"]:12} {n["node_definition"]:12} {n["state"]}')   # e.g. r1  iosv  BOOTED

state = s.get(f"{CML}/api/v0/labs/{LAB}/lab_element_state", timeout=10).json()   # nodes, interfaces, links
print("links:", state["links"])                        # link ID -> STARTED / STOPPED
