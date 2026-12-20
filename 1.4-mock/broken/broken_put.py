"""Mock task 5: this should create Loopback141 on cat8Kv71. Find and fix the bugs."""
import os
import requests

URL = "https://192.168.89.71/restconf/data/Cisco-IOS-XE-native:native/interface/Loopback=141"
body = {"Cisco-IOS-XE-native:Loopback": [{"name": 141, "description": "BROKEN-1.4"}]}

r = requests.put(URL, data=body,
                 auth=("DEVICE_USERNAME", "DEVICE_PASSWORD"),
                 headers={"Accept": "application/json"})
print("done", r.status_code)
