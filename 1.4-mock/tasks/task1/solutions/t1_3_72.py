"""Task 1-3 (solution): check the OSPF neighbor on Gi4 on cat8Kv72."""
import os                                        # read the environment variables
import requests                                  # send HTTP (RESTCONF) requests
import urllib3                                   # the library under requests

urllib3.disable_warnings()                       # lab routers: self-signed certificates, hide the warning

host = os.environ["CAT8KV72"]                    # cat8Kv72's IP
username = os.environ["DEVICE_USERNAME"]         # the routers' username
password = os.environ["DEVICE_PASSWORD"]         # the routers' password

headers = {
    "Accept": "application/yang-data+json",          # we want YANG JSON back
}

url = (f"https://{host}/restconf/data/Cisco-IOS-XE-ospf-oper:ospf-oper-data"   # OSPF state (read-only)
       "/ospfv2-instance=104"                    # process 104
       "/ospfv2-area=0"                          # area 0
       "/ospfv2-interface=GigabitEthernet4"      # interface Gi4
       "/ospfv2-neighbor")                       # its neighbors

r = requests.get(url, headers=headers, auth=(username, password), verify=False, timeout=15)   # GET = read
print("cat8Kv72 status:", r.status_code)         # 200 = found, 404 = nothing yet

if r.status_code == 200:                         # neighbors found
    for n in r.json()["Cisco-IOS-XE-ospf-oper:ospfv2-neighbor"]:   # one line per neighbor
        print(n["address"], n["state"])          # e.g. 10.71.72.71 ospf-nbr-full
else:                                            # no neighbor yet
    print("no neighbor yet: do 1-1 and 1-2 on both routers, wait about 40 s, run again")
