"""Step 4.2: create one extended ACL on cat8Kv71 with RESTCONF (one device, one JSON body, PATCH).

  python3 02b_restconf_acl.py --dry-run      only print what would be sent
  python3 02b_restconf_acl.py                send it
"""
import os                                        # read the environment variables
import sys                                       # read --dry-run (optional)
import json                                      # print the body nicely (for --dry-run)
import requests                                  # send HTTP (RESTCONF) requests
import urllib3                                   # the library under requests

urllib3.disable_warnings()                       # lab routers: self-signed certificates, hide the warning

host = os.environ["CAT8KV71"]                    # cat8Kv71's IP (for cat8Kv72: change it to CAT8KV72 and run again)
username = os.environ["DEVICE_USERNAME"]         # the routers' username
password = os.environ["DEVICE_PASSWORD"]         # the routers' password

url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/ip/access-list"   # the "ip access-list" part

headers = {
    "Content-Type": "application/yang-data+json",    # we send YANG JSON
    "Accept": "application/yang-data+json",          # we want YANG JSON back
}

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
                            "dst-any": [None],                # destination any (an "empty" leaf: [None] is sent as [null])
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

# Optional: --dry-run prints what would be sent, and sends nothing (safe to try first)
if "--dry-run" in sys.argv:                      # you typed: python3 02b_restconf_acl.py --dry-run
    print("PATCH", url)                          # the method and the URL
    print(json.dumps(body, indent=2))            # the body, as JSON
    sys.exit(0)                                  # stop here: nothing is sent

r = requests.patch(url, json=body, headers=headers, auth=(username, password), verify=False, timeout=15)   # PATCH = merge
print("cat8Kv71 ACL PY-AUTOCOR-IN:", r.status_code)   # 204 = done
if r.status_code >= 400:                         # 4xx/5xx: the router said no
    print(r.text)                                # its message tells you why
