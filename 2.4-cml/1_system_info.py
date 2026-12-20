# Task 1: is CML up, and which version? (no login needed)
import os                                              # read environment variables
import requests                                        # HTTP library
import urllib3                                         # only to hide one warning

urllib3.disable_warnings()                             # CML uses a self-signed certificate: hide the warning

CML = os.environ["CML_URL"]                            # e.g. https://192.168.1.50 (no / at the end)

r = requests.get(f"{CML}/api/v0/system_information",   # the only call that needs no token
                 verify=False, timeout=10)             # verify=False: self-signed certificate
print("status: ", r.status_code)                       # 200 = CML answered
info = r.json()                                        # the answer as a dictionary
print("version:", info["version"])                     # e.g. 2.9.0+build...
print("ready:  ", info["ready"])                       # True = CML can run labs
