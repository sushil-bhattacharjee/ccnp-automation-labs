# Exercise 2: find the lab whose title is LAB_TITLE and stop it
import os                                              # read environment variables
import requests                                        # HTTP library
import urllib3                                         # only to hide one warning

urllib3.disable_warnings()                             # self-signed certificate: hide the warning
CML = os.environ["CML_URL"]                            # e.g. https://192.168.1.50
TITLE = os.environ.get("LAB_TITLE", "2.4-ospf-test")   # the lab to stop

s = requests.Session()                                 # one session for all requests
s.verify = False                                       # self-signed certificate
login = {"username": os.environ["CML_USERNAME"], "password": os.environ["CML_PASSWORD"]}
token = s.post(f"{CML}/api/v0/authenticate", json=login, timeout=10).json()   # log in
s.headers["Authorization"] = f"Bearer {token}"         # use the token from now on

for lab_id in s.get(f"{CML}/api/v0/____", timeout=10).json():      # TODO: the list of lab IDs
    lab = s.get(f"{CML}/api/v0/labs/{lab_id}", timeout=10).json()  # details of one lab
    if lab["____"] == TITLE:                           # TODO: the key that holds the title
        r = s.____(f"{CML}/api/v0/labs/{lab_id}/stop", timeout=30)  # TODO: the HTTP method
        print("stopped", lab_id, r.status_code)        # 204
