"""Task 3-1 (exercise): create Loopback140 with its IP on cat8Kv72. Fill in every ____ , then run it."""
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

url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/interface"   # the "interface" part

body = {
    "Cisco-IOS-XE-native:interface": {
        "Loopback": [                            # a list: one item per loopback
            {
                "name": ____,                     # TODO 2: the loopback number
                "ip": {
                    "address": {
                        "primary": {
                            "address": "____",   # TODO 3: cat8Kv72's loopback IP
                            "mask": "255.255.255.255",   # ... 255.255.255.255
                        }
                    }
                },
            }
        ]
    }
}

r = requests.patch(url, json=body, headers=headers, auth=(username, password), verify=False, timeout=15)   # PATCH = merge into what is there
print("cat8Kv72 Loopback140:", r.status_code)   # 204 = done
if r.status_code >= 400:                         # 4xx/5xx: the router said no
    print(r.text)                                # its message tells you why
