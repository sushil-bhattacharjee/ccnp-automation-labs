"""Task 2-1 (exercise): create ACL PY-AUTOCOR-IN on cat8Kv72. Fill in every ____ , then run it."""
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

url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/ip/access-list"   # the "ip access-list" part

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

r = requests.____(url, json=body, headers=headers, auth=(username, password), verify=False, timeout=15)   # TODO 2: the method that merges
print("cat8Kv72 ACL PY-AUTOCOR-IN:", r.status_code)   # 204 = done
if r.status_code >= 400:                         # 4xx/5xx: the router said no
    print(r.text)                                # its message tells you why
