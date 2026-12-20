"""Task 1-2 (solution): put Gi4 into OSPF 104, area 0 on cat8Kv72."""
import os                                        # read the environment variables
import requests                                  # send HTTP (RESTCONF) requests
import urllib3                                   # the library under requests

urllib3.disable_warnings()                       # lab routers: self-signed certificates, hide the warning

host = os.environ["CAT8KV72"]                    # cat8Kv72's IP
username = os.environ["DEVICE_USERNAME"]         # the routers' username
password = os.environ["DEVICE_PASSWORD"]         # the routers' password

headers = {
    "Content-Type": "application/yang-data+json",    # we send YANG JSON
    "Accept": "application/yang-data+json",          # we want YANG JSON back
}

url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/interface/GigabitEthernet=4"   # interface GigabitEthernet4

body = {
    "Cisco-IOS-XE-native:GigabitEthernet": [     # interface GigabitEthernet ...
        {
            "name": "4",                         # ... 4
            "ip": {
                "Cisco-IOS-XE-ospf:router-ospf": {   # ip ospf (the OSPF model adds this to the interface)
                    "ospf": {
                        "process-id": [          # a list: one item per process
                            {
                                "id": 104,       # ip ospf 104 ...
                                "area": [{"area-id": 0}],   # ... area 0
                            }
                        ]
                    }
                }
            },
        }
    ]
}

r = requests.patch(url, json=body, headers=headers, auth=(username, password), verify=False, timeout=15)   # PATCH = merge into what is there
print("cat8Kv72 Gi4 ip ospf 104 area 0:", r.status_code)   # 204 = done
if r.status_code >= 400:                         # 4xx/5xx: the router said no
    print(r.text)                                # its message tells you why
