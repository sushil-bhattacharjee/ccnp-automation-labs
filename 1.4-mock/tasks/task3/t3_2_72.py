"""Task 3-2 (exercise): add Loopback140 to OSPF 104 with cost 10 on cat8Kv72. Fill in every ____ , then run it."""
import os                                        # read the environment variables
import requests                                  # send HTTP (RESTCONF) requests
import urllib3                                   # the library under requests

urllib3.disable_warnings()                       # lab routers: self-signed certificates, hide the warning

host = os.environ["____"]                    # TODO 1: the variable that holds cat8Kv72's IP
username = os.environ["DEVICE_USERNAME"]         # the routers' username
password = os.environ["DEVICE_PASSWORD"]         # the routers' password

headers = {
    "Content-Type": "application/yang-data+json",    # we send YANG JSON
    "Accept": "application/yang-data+json",          # we want YANG JSON back
}

url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/interface/Loopback=140"   # interface Loopback140

body = {
    "Cisco-IOS-XE-native:Loopback": [
        {
            "name": 140,                         # interface Loopback140
            "ip": {
                "Cisco-IOS-XE-ospf:router-ospf": {   # ip ospf ...
                    "ospf": {
                        "process-id": [
                            {"id": 104, "area": [{"area-id": 0}]}   # ip ospf 104 area 0
                        ],
                        "cost": ____,              # TODO 2: the OSPF cost
                    }
                }
            },
        }
    ]
}

r = requests.patch(url, json=body, headers=headers, auth=(username, password), verify=False, timeout=15)   # PATCH = merge into what is there
print("cat8Kv72 Loopback140 ospf 104 cost 10:", r.status_code)   # 204 = done
if r.status_code >= 400:                         # 4xx/5xx: the router said no
    print(r.text)                                # its message tells you why
