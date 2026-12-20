"""Step 4.1.7: OSPF 104 on both routers in one script: process, Gi4, then check the neighbors.

Already configured from steps 4.1.1-4.1.6? Remove it first (see the page), then:
  python3 02a_restconf_ospf.py --dry-run     only print what would be sent
  python3 02a_restconf_ospf.py               send it (PATCH = merge: safe to run again)
"""
import os                                        # read the environment variables
import sys                                       # read --dry-run
import json                                      # print the body nicely
import time                                      # wait for the neighbors
import requests                                  # send HTTP (RESTCONF) requests
import urllib3                                   # the library under requests
import yaml                                      # read device_config.yml

urllib3.disable_warnings()                       # lab routers: self-signed certificates, hide the warning
dry_run = "--dry-run" in sys.argv                # True if you typed --dry-run

device_config = yaml.safe_load(open("device_config.yml"))   # what we want on the devices
ospf = device_config["ospf"]                     # {"process_id": 104, "interface": "4", "area": 0, ...}
pid = ospf["process_id"]                         # 104
intf = ospf["interface"]                         # "4" = GigabitEthernet4
area = ospf["area"]                              # 0

headers = {
    "Content-Type": "application/yang-data+json",    # we send YANG JSON
    "Accept": "application/yang-data+json",          # we want YANG JSON back
}
auth = (os.environ["DEVICE_USERNAME"], os.environ["DEVICE_PASSWORD"])   # set by the lab workstation


def send(name, url, body):                       # PATCH one body to one URL (or just print it)
    if dry_run:                                  # dry run: print only
        print(f"--- {name}: PATCH {url}")
        print(json.dumps(body, indent=2))
        return                                   # nothing sent
    r = requests.patch(url, json=body, headers=headers, auth=auth, verify=False, timeout=15)   # send it
    print(name, url.split("/")[-1], r.status_code)   # 204 = done
    if r.status_code >= 400:                     # 4xx/5xx: the router said no
        print(r.text)                            # its message tells you why
        sys.exit(1)                              # stop here


for name, router in device_config["routers"].items():   # name = "cat8Kv71", router = {"host": ..., "router_id": ...}

    # 1) router ospf 104 / router-id (steps 4.1.1 and 4.1.2)
    url = f"https://{router['host']}/restconf/data/Cisco-IOS-XE-native:native/router"
    body = {
        "Cisco-IOS-XE-native:router": {
            "Cisco-IOS-XE-ospf:router-ospf": {
                "ospf": {
                    "process-id": [
                        {"id": pid, "router-id": router["router_id"]}   # router ospf 104 / router-id 10.71.72.71
                    ]
                }
            }
        }
    }
    send(name, url, body)                        # the process must exist before the interface

    # 2) interface Gi4 / ip ospf 104 area 0 (steps 4.1.3 and 4.1.4)
    url = f"https://{router['host']}/restconf/data/Cisco-IOS-XE-native:native/interface/GigabitEthernet={intf}"
    body = {
        "Cisco-IOS-XE-native:GigabitEthernet": {
            "name": intf,                        # interface GigabitEthernet4
            "ip": {
                "Cisco-IOS-XE-ospf:router-ospf": {
                    "ospf": {
                        "process-id": [
                            {"id": pid, "area": [{"area-id": area}]}   # ip ospf 104 area 0
                        ]
                    }
                }
            },
        }
    }
    send(name, url, body)

if dry_run:                                      # nothing was sent, so nothing to check
    sys.exit(0)

# 3) check the neighbors (steps 4.1.5 and 4.1.6)
print("waiting 40 s for OSPF to come up ...")
time.sleep(40)                                   # hello + dead timers: neighbors need a little time

for name, router in device_config["routers"].items():   # ask each router
    url = f"https://{router['host']}/restconf/data/Cisco-IOS-XE-ospf-oper:ospf-oper-data/ospfv2-instance={pid}/ospfv2-area={area}/ospfv2-interface=GigabitEthernet{intf}/ospfv2-neighbor"
    r = requests.get(url, headers=headers, auth=auth, verify=False, timeout=15)   # GET = read
    if r.status_code == 200:                     # neighbors found
        for n in r.json()["Cisco-IOS-XE-ospf-oper:ospfv2-neighbor"]:   # one line per neighbor
            print(name, "neighbor", n["address"], n["state"])          # e.g. cat8Kv71 neighbor 10.71.72.72 ospf-nbr-full
    else:                                        # 404 = no neighbor yet
        print(name, "no neighbor yet:", r.status_code, "- wait a little and run again")
