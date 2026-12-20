"""Task 1 (optional): 1-1, 1-2 and 1-3 for both routers in one script."""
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
    {"name": "cat8Kv71", "host": os.environ["CAT8KV71"], "router_id": "10.71.72.71"},
    {"name": "cat8Kv72", "host": os.environ["CAT8KV72"], "router_id": "10.71.72.72"},
]

for r in routers:                                # 1-1 and 1-2 on each router
    base = f"https://{r['host']}/restconf/data/Cisco-IOS-XE-native:native"   # every config URL starts like this

    body = {"Cisco-IOS-XE-native:router": {"Cisco-IOS-XE-ospf:router-ospf": {"ospf": {
        "process-id": [{"id": 104, "router-id": r["router_id"]}]}}}}           # 1-1: router ospf 104
    resp = requests.patch(base + "/router", json=body, headers=headers, auth=auth, verify=False, timeout=15)
    print(r["name"], "router ospf 104:", resp.status_code)   # 204 = done

    body = {"Cisco-IOS-XE-native:GigabitEthernet": [{"name": "4", "ip": {"Cisco-IOS-XE-ospf:router-ospf": {"ospf": {
        "process-id": [{"id": 104, "area": [{"area-id": 0}]}]}}}}]}             # 1-2: Gi4 in area 0
    resp = requests.patch(base + "/interface/GigabitEthernet=4", json=body, headers=headers, auth=auth, verify=False, timeout=15)
    print(r["name"], "Gi4 ip ospf 104 area 0:", resp.status_code)   # 204 = done

print("waiting 40 s for OSPF ...")
time.sleep(40)                                   # the neighbors need a little time

for r in routers:                                # 1-3 on each router
    url = (f"https://{r['host']}/restconf/data/Cisco-IOS-XE-ospf-oper:ospf-oper-data"
           "/ospfv2-instance=104/ospfv2-area=0/ospfv2-interface=GigabitEthernet4/ospfv2-neighbor")
    resp = requests.get(url, headers=headers, auth=auth, verify=False, timeout=15)   # GET = read
    if resp.status_code == 200:                  # neighbors found
        for n in resp.json()["Cisco-IOS-XE-ospf-oper:ospfv2-neighbor"]:
            print(r["name"], "neighbor", n["address"], n["state"])
    else:
        print(r["name"], "no neighbor yet:", resp.status_code)
