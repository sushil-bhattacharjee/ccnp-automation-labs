"""Rollback: remove Loopback131 from the routers with a RESTCONF DELETE, then check it is gone."""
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
with open("reports/rollback.txt", "w") as report:
    for ip in ROUTERS:
        url = f"https://{ip}/restconf/data/Cisco-IOS-XE-native:native/interface/Loopback=131"
        resp = requests.delete(url, auth=(USERNAME, PASSWORD), headers=headers, verify=False)
        check = requests.get(url, auth=(USERNAME, PASSWORD), headers=headers, verify=False)
        if check.status_code == 404:          # 404 = gone (removed now, or was never there)
            result = "PASS"
        else:
            result = "FAIL"
            all_ok = False
        line = f"{ip}: DELETE {resp.status_code} {resp.reason}, check GET {check.status_code} -> {result}"
        print(line)
        report.write(line + "\n")

if not all_ok:
    raise SystemExit("FAIL: Loopback131 is still there (401 = check the login)")
print("PASS: Loopback131 is gone")
