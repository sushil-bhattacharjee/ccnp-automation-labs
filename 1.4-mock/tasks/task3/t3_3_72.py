"""Task 3-3 (exercise): read Loopback140 back on cat8Kv72. Fill in every ____ , then run it."""
import os                                        # read the environment variables
import requests                                  # send HTTP (RESTCONF) requests
import urllib3                                   # the library under requests

urllib3.disable_warnings()                       # lab routers: self-signed certificates, hide the warning

host = os.environ["____"]                    # TODO 1: the variable that holds cat8Kv72's IP
username = os.environ["DEVICE_USERNAME"]         # the routers' username
password = os.environ["DEVICE_PASSWORD"]         # the routers' password

headers = {
    "Accept": "application/yang-data+json",          # we want YANG JSON back
}

url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/interface/Loopback=____"   # TODO 2: the loopback number

r = requests.get(url, headers=headers, auth=(username, password), verify=False, timeout=15)   # GET = read
print("cat8Kv72 status:", r.status_code)         # 200 = found, 404 = no Loopback140

if r.status_code == 200:                         # found
    lo = r.json()["Cisco-IOS-XE-native:Loopback"][0]   # a list with one interface: take it
    print("ip  :", lo["ip"]["address"]["primary"]["address"])   # e.g. 10.140.72.1
    print("ospf:", lo["ip"]["Cisco-IOS-XE-ospf:router-ospf"]["ospf"])   # process 104, area 0, cost 10
