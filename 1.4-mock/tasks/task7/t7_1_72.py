"""Task 7-1 (exercise): remove Loopback140, the ACL and OSPF 104 on cat8Kv72. Fill in every ____ , then run it."""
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

base = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native"   # every URL starts like this

urls = [                                         # what to delete, in this order (the reverse of how we built it)
    base + "/interface/Loopback=140",                                         # no interface Loopback140
    base + "/ip/access-list/Cisco-IOS-XE-acl:extended=PY-AUTOCOR-IN",         # no ip access-list extended PY-AUTOCOR-IN
    base + "/interface/GigabitEthernet=4/ip/Cisco-IOS-XE-ospf:router-ospf",   # Gi4: no ip ospf 104 area 0 (its IP stays)
    base + "/router/Cisco-IOS-XE-ospf:router-ospf/ospf/process-id=104",       # no router ospf 104 (last)
]

for url in urls:                                 # one delete at a time
    r = requests.____(url, headers=headers, auth=(username, password), verify=False, timeout=15)   # TODO 2: the method that removes
    print(r.status_code, url.split("/")[-1])     # 204 = removed, 404 = already gone
