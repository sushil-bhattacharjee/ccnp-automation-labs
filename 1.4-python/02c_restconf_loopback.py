"""Step 4.3: create Loopback140 on every router, with RESTCONF. It uses OSPF 104: run 4.1 first.

  python3 02c_restconf_loopback.py --dry-run     only print what would be sent
  python3 02c_restconf_loopback.py               send it (PUT = create or replace: safe to run again)
"""
import os                                        # read the environment variables
import sys                                       # read --dry-run
import json                                      # print the body nicely
import requests                                  # send HTTP (RESTCONF) requests
import urllib3                                   # the library under requests
import yaml                                      # read device_config.yml

urllib3.disable_warnings()                       # lab routers: self-signed certificates, hide the warning
dry_run = "--dry-run" in sys.argv                # True if you typed --dry-run

device_config = yaml.safe_load(open("device_config.yml"))   # what we want on the devices
ospf = device_config["ospf"]                     # {"process_id": 104, "interface": "4", "area": 0, "cost": 10}

headers = {
    "Content-Type": "application/yang-data+json",    # we send JSON
    "Accept": "application/yang-data+json",          # we want JSON back
}
auth = (os.environ["DEVICE_USERNAME"], os.environ["DEVICE_PASSWORD"])   # set by the lab workstation

for name, router in device_config["routers"].items():   # name = "cat8Kv71", router = {"host": ..., "loopback": 140, ...}
    base = f"https://{router['host']}/restconf/data/Cisco-IOS-XE-native:native"   # every URL starts like this
    url = base + "/interface/Loopback=" + str(router["loopback"])                 # interface Loopback140

    address = {
        "primary": {
            "address": router["loopback_ip"],    # ip address 10.140.71.1 ...
            "mask": "255.255.255.255",           # ... 255.255.255.255
        }
    }
    ospf_settings = {
        "ospf": {
            "process-id": [
                {
                    "id": ospf["process_id"],                # ip ospf 104 ...
                    "area": [{"area-id": ospf["area"]}],     # ... area 0
                }
            ],
            "cost": ospf["cost"],                # ip ospf cost 10
        }
    }
    body = {
        "Cisco-IOS-XE-native:Loopback": [
            {
                "name": router["loopback"],                  # interface Loopback140
                "description": "AUTOCOR-1.4 managed by Python",
                "ip": {
                    "address": address,
                    "Cisco-IOS-XE-ospf:router-ospf": ospf_settings,
                },
            }
        ]
    }

    if dry_run:                                  # dry run: print only
        print(f"--- {name}: PUT {url}")
        print(json.dumps(body, indent=2))
        continue                                 # next router, nothing sent

    r = requests.put(url, json=body, headers=headers, auth=auth, verify=False, timeout=15)   # send it
    print(name, "Loopback", r.status_code)       # 201 = created, 204 = replaced
    if r.status_code >= 400:                     # 4xx/5xx: the router said no
        print(r.text)                            # its error message tells you why
        sys.exit(1)                              # stop here
