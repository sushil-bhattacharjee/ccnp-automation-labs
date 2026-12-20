# Task 2: log in once, then list every lab with its title, state and size
import os                                              # read environment variables
import requests                                        # HTTP library
import urllib3                                         # only to hide one warning

urllib3.disable_warnings()                             # self-signed certificate: hide the warning
CML = os.environ["CML_URL"]                            # e.g. https://192.168.1.50

s = requests.Session()                                 # one session: keeps the token for every request
s.verify = False                                       # self-signed certificate

login = {"username": os.environ["CML_USERNAME"],       # from the environment, never in the file
         "password": os.environ["CML_PASSWORD"]}
r = s.post(f"{CML}/api/v0/authenticate", json=login, timeout=10)   # log in
r.raise_for_status()                                   # wrong password -> 403 -> stop here
token = r.json()                                       # the answer is just the token (a JSON string)
s.headers["Authorization"] = f"Bearer {token}"         # every later request carries it

lab_ids = s.get(f"{CML}/api/v0/labs", timeout=10).json()          # a list of lab IDs only
print(len(lab_ids), "lab(s)")                          # how many labs this user can see
for lab_id in lab_ids:                                 # ask for the details of each one
    lab = s.get(f"{CML}/api/v0/labs/{lab_id}", timeout=10).json()
    print(lab_id, "|", lab["lab_title"], "|", lab["state"], "|",   # title and STARTED / STOPPED / DEFINED_ON_CORE
          lab["node_count"], "nodes,", lab["link_count"], "links")
