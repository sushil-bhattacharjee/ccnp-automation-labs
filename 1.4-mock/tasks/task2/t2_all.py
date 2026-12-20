"""Task 2 (optional): 2-1 and 2-2 for both routers in one script."""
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

body = {
    "Cisco-IOS-XE-native:access-list": {         # ip access-list ...
        "Cisco-IOS-XE-acl:extended": [           # ... extended (a list: one item per ACL)
            {
                "name": "PY-AUTOCOR-IN",         # ip access-list extended PY-AUTOCOR-IN
                "access-list-seq-rule": [        # its lines, one item each
                    {
                        "sequence": "10",        # 10 permit tcp 192.168.89.0 0.0.0.255 any eq 22
                        "ace-rule": {
                            "action": "permit",
                            "protocol": "tcp",
                            "ipv4-address": "192.168.89.0",   # source network
                            "mask": "0.0.0.255",              # its wildcard
                            "dst-any": [None],                # destination any (an "empty" leaf: [None] = [null])
                            "dst-eq": 22,                     # eq 22 (SSH)
                        },
                    },
                    {
                        "sequence": "20",        # 20 permit icmp any any
                        "ace-rule": {"action": "permit", "protocol": "icmp", "any": [None], "dst-any": [None]},
                    },
                    {
                        "sequence": "30",        # 30 deny ip any any log
                        "ace-rule": {"action": "deny", "protocol": "ip", "any": [None], "dst-any": [None], "log": [None]},
                    },
                ],
            }
        ]
    }
}

for r in routers:                                # each router
    base = f"https://{r['host']}/restconf/data/Cisco-IOS-XE-native:native/ip/access-list"   # the "ip access-list" part
    resp = requests.patch(base, json=body, headers=headers, auth=auth, verify=False, timeout=15)   # 2-1: create it
    print(r["name"], "ACL PY-AUTOCOR-IN:", resp.status_code)   # 204 = done

    resp = requests.get(base + "/Cisco-IOS-XE-acl:extended=PY-AUTOCOR-IN", headers=headers, auth=auth, verify=False, timeout=15)
    for line in resp.json()["Cisco-IOS-XE-acl:extended"][0]["access-list-seq-rule"]:   # 2-2: read it back
        print(r["name"], line["sequence"], line["ace-rule"]["action"], line["ace-rule"]["protocol"])
