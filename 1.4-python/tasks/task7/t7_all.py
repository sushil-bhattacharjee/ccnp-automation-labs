"""Task 7 (optional): 7-1 for both routers and 7-2, in one script."""
import os                                        # read the environment variables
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

for r in routers:                                # 7-1 on each router
    base = f"https://{r['host']}/restconf/data/Cisco-IOS-XE-native:native"
    for path in ["/interface/Loopback=140",
                 "/ip/access-list/Cisco-IOS-XE-acl:extended=PY-AUTOCOR-IN",
                 "/interface/GigabitEthernet=4/ip/Cisco-IOS-XE-ospf:router-ospf",
                 "/router/Cisco-IOS-XE-ospf:router-ospf/ospf/process-id=104"]:   # the reverse of how we built it
        resp = requests.delete(base + path, headers=headers, auth=auth, verify=False, timeout=15)
        print(r["name"], resp.status_code, path.split("/")[-1])   # 204 = removed, 404 = already gone

from netmiko import ConnectHandler               # 7-2: the VLANs, over SSH
conn = ConnectHandler(device_type="cisco_nxos", host=os.environ["NX9K73"],
                      username=auth[0], password=auth[1])
conn.send_config_set(["no vlan 110", "no vlan 120"])
conn.disconnect()
print("nx9K73: VLANs 110 and 120 removed")
