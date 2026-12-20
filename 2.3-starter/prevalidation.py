"""Prevalidation: pass only if Loopback131 is NOT on the routers yet."""
import os

import requests
import urllib3

urllib3.disable_warnings()                    # lab routers: self-signed certificates

USERNAME = os.environ["DEVICE_USERNAME"]      # from Settings -> CI/CD -> Variables
PASSWORD = os.environ["DEVICE_PASSWORD"]

ROUTERS = ["192.168.89.71", "192.168.89.72"]  # cat8Kv71, cat8Kv72
headers = {"Accept": "application/yang-data+json"}

all_ok = True
os.makedirs("reports", exist_ok=True)
with open("reports/prevalidation.txt", "w") as report:
    for ip in ROUTERS:
        url = f"https://{ip}/restconf/data/Cisco-IOS-XE-native:native/interface/Loopback=131"
        resp = requests.get(url, auth=(USERNAME, PASSWORD), headers=headers, verify=False)
        if resp.status_code == 404:           # 404 = not there = OK to deploy
            result = "PASS"
        else:                                 # 200 = already there, 401 = wrong login
            result = "FAIL"
            all_ok = False
        line = f"{ip}: {resp.status_code} {resp.reason} -> {result}"
        print(line)
        report.write(line + "\n")

if not all_ok:
    raise SystemExit("FAIL: Loopback131 is already there (200) or the login is wrong (401)")
print("PASS: Loopback131 is not there yet")
