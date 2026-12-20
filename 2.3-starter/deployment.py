"""Deploy: add Loopback131 to the routers with a RESTCONF PATCH."""
import os

import requests
import urllib3

urllib3.disable_warnings()                    # lab routers: self-signed certificates

USERNAME = os.environ["DEVICE_USERNAME"]      # from Settings -> CI/CD -> Variables
PASSWORD = os.environ["DEVICE_PASSWORD"]

ROUTERS = {                                   # router IP: its Loopback131 address
    "192.168.89.71": "10.131.71.1",           # cat8Kv71
    "192.168.89.72": "10.131.72.1",           # cat8Kv72
}
headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
}

all_ok = True
os.makedirs("reports", exist_ok=True)
with open("reports/deploy.txt", "w") as report:
    for ip, loopback_ip in ROUTERS.items():
        url = f"https://{ip}/restconf/data/Cisco-IOS-XE-native:native/interface"
        payload = {
            "Cisco-IOS-XE-native:interface": {
                "Loopback": [
                    {
                        "name": 131,
                        "ip": {"address": {"primary": {"address": loopback_ip, "mask": "255.255.255.255"}}},
                    }
                ]
            }
        }
        resp = requests.patch(url, auth=(USERNAME, PASSWORD), headers=headers, json=payload, verify=False)
        if resp.status_code == 204:           # 204 No Content = done
            result = "PASS"
        else:
            result = "FAIL"
            all_ok = False
        line = f"{ip}: Loopback131 {loopback_ip} -> {resp.status_code} {resp.reason} -> {result}"
        print(line)
        report.write(line + "\n")

if not all_ok:
    raise SystemExit("FAIL: a router refused the change (401 = check the login)")
print("PASS: Loopback131 sent to both routers")
