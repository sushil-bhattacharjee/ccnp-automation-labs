"""Task 3 (optional): 3-1, 3-2 and 3-3 for both routers in one script."""
import os                                        # read the environment variables
import time                                      # wait between steps
import requests                                  # send HTTP (RESTCONF) requests
import urllib3                                   # the library under requests

urllib3.disable_warnings()                       # lab routers: self-signed certificates, hide the warning
auth = (os.environ["DEVICE_USERNAME"], os.environ["DEVICE_PASSWORD"])   # username and password
headers = {
    "Content-Type": "application/yang-data+json",    # we send YANG JSON
    "Accept": "application/yang-data+json",          # we want YANG JSON back
}

routers = [                                      # one dict per router: only what differs
    {"name": "cat8Kv71", "host": os.environ["CAT8KV71"], "router_id": "10.71.72.71", "loopback_ip": "10.140.71.1"},
    {"name": "cat8Kv72", "host": os.environ["CAT8KV72"], "router_id": "10.71.72.72", "loopback_ip": "10.140.72.1"},
]

for r in routers:                                # each router
    base = f"https://{r['host']}/restconf/data/Cisco-IOS-XE-native:native/interface"   # the "interface" part

    body = {"Cisco-IOS-XE-native:interface": {"Loopback": [{"name": 140, "ip": {"address": {"primary": {
        "address": r["loopback_ip"], "mask": "255.255.255.255"}}}}]}}            # 3-1: Loopback140 + IP
    resp = requests.patch(base, json=body, headers=headers, auth=auth, verify=False, timeout=15)
    print(r["name"], "Loopback140:", resp.status_code)   # 204 = done

    body = {"Cisco-IOS-XE-native:Loopback": [{"name": 140, "ip": {"Cisco-IOS-XE-ospf:router-ospf": {"ospf": {
        "process-id": [{"id": 104, "area": [{"area-id": 0}]}], "cost": 10}}}}]}   # 3-2: OSPF 104, cost 10
    resp = requests.patch(base + "/Loopback=140", json=body, headers=headers, auth=auth, verify=False, timeout=15)
    print(r["name"], "Loopback140 ospf:", resp.status_code)   # 204 = done

    resp = requests.get(base + "/Loopback=140", headers=headers, auth=auth, verify=False, timeout=15)   # 3-3: read it
    lo = resp.json()["Cisco-IOS-XE-native:Loopback"][0]
    print(r["name"], lo["ip"]["address"]["primary"]["address"], lo["ip"]["Cisco-IOS-XE-ospf:router-ospf"]["ospf"])
