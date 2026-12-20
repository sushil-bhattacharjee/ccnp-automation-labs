"""Task 2-2 (solution): read the ACL back on cat8Kv72."""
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

url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/ip/access-list/Cisco-IOS-XE-acl:extended=PY-AUTOCOR-IN"   # one ACL, by name

r = requests.get(url, headers=headers, auth=(username, password), verify=False, timeout=15)   # GET = read
print("cat8Kv72 status:", r.status_code)         # 200 = found, 404 = no such ACL

if r.status_code == 200:                         # found
    acl = r.json()["Cisco-IOS-XE-acl:extended"][0]   # a list with one ACL: take it
    for line in acl["access-list-seq-rule"]:     # one item per ACL line
        print(line["sequence"], line["ace-rule"]["action"], line["ace-rule"]["protocol"])   # e.g. 10 permit tcp
