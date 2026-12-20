# Exercise 1: count the nodes of a lab by state, e.g. {'BOOTED': 2, 'STOPPED': 1}
import os                                              # read environment variables
import requests                                        # HTTP library
import urllib3                                         # only to hide one warning

urllib3.disable_warnings()                             # self-signed certificate: hide the warning
CML = os.environ["CML_URL"]                            # e.g. https://192.168.1.50
LAB = os.environ["LAB_ID"]                             # a lab ID from Task 2

s = requests.Session()                                 # one session for all requests
s.verify = False                                       # self-signed certificate
login = {"username": os.environ["CML_USERNAME"], "password": os.environ["CML_PASSWORD"]}
token = s.post(f"{CML}/api/v0/____", json=login, timeout=10).json()   # TODO: the login path
s.headers["Authorization"] = f"____ {token}"           # TODO: the word before the token

nodes = s.get(f"{CML}/api/v0/labs/{LAB}/nodes", params={"data": "____"}, timeout=10).json()   # TODO: full details
count = {}                                             # state -> number of nodes
for n in nodes:
    st = n["____"]                                     # TODO: the key that holds the state
    count[st] = count.get(st, 0) + 1                   # add one for this state
print(count)
