# Exercise 3: save every lab as a YAML file named <title>.yaml (a backup of your topologies)
import os                                              # read environment variables
import requests                                        # HTTP library
import urllib3                                         # only to hide one warning

urllib3.disable_warnings()                             # self-signed certificate: hide the warning
CML = os.environ["CML_URL"]                            # e.g. https://192.168.1.50

s = requests.Session()                                 # one session for all requests
s.verify = False                                       # self-signed certificate
login = {"username": os.environ["CML_USERNAME"], "password": os.environ["CML_PASSWORD"]}
token = s.post(f"{CML}/api/v0/authenticate", json=login, timeout=10).json()   # log in
s.headers["Authorization"] = f"Bearer {token}"         # use the token from now on

for lab_id in s.get(f"{CML}/api/v0/labs", timeout=10).json():      # every lab
    title = s.get(f"{CML}/api/v0/labs/{lab_id}", timeout=10).json()["lab_title"]
    yaml_text = s.get(f"{CML}/api/v0/labs/{lab_id}/____", timeout=10).____   # TODO: the export path, and text not JSON
    with open(f"{title}.yaml", "w") as f:              # one file per lab
        f.write(yaml_text)
    print("saved", f"{title}.yaml")
