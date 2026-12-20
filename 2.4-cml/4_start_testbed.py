# Task 4: start a lab, wait until every node has booted, save its pyATS testbed
import os                                              # read environment variables
import time                                            # to wait between checks
import requests                                        # HTTP library
import urllib3                                         # only to hide one warning

urllib3.disable_warnings()                             # self-signed certificate: hide the warning
CML = os.environ["CML_URL"]                            # e.g. https://192.168.1.50
LAB = os.environ["LAB_ID"]                             # the lab to start

s = requests.Session()                                 # one session for all requests
s.verify = False                                       # self-signed certificate
login = {"username": os.environ["CML_USERNAME"], "password": os.environ["CML_PASSWORD"]}
token = s.post(f"{CML}/api/v0/authenticate", json=login, timeout=10).json()   # log in
s.headers["Authorization"] = f"Bearer {token}"         # use the token from now on

r = s.put(f"{CML}/api/v0/labs/{LAB}/start", timeout=30)              # start every node of the lab
print("start:", r.status_code)                         # 204 = accepted (no body)

for i in range(60):                                    # check every 10 s, at most 10 minutes
    done = s.get(f"{CML}/api/v0/labs/{LAB}/check_if_converged", timeout=10).json()   # True / False
    print("converged:", done)                          # False while the nodes boot
    if done:                                           # every node has booted
        break                                          # stop waiting
    time.sleep(10)                                     # wait, then ask again

testbed = s.get(f"{CML}/api/v0/labs/{LAB}/pyats_testbed", timeout=10).text   # YAML text, not JSON
with open("cml_testbed.yaml", "w") as f:               # save it for pyATS (3.4)
    f.write(testbed)
print("saved cml_testbed.yaml")                        # pyats parse ... --testbed-file cml_testbed.yaml
