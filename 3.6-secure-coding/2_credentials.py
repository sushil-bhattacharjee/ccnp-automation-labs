# Task 2: credentials from the environment, TLS checked, nothing secret printed
import os                                              # read environment variables
import sys                                             # stop with a clear message
import requests                                        # HTTP library

USER = os.environ.get("DEVICE_USERNAME")               # set once in the shell, never in the file
PASSWORD = os.environ.get("DEVICE_PASSWORD")           # read -rsp DEVICE_PASSWORD: not shown, not in history
if not USER or not PASSWORD:                           # fail early, say what to do, show no value
    sys.exit("DEVICE_USERNAME / DEVICE_PASSWORD not set: export DEVICE_USERNAME=...; read -rsp 'Password: ' DEVICE_PASSWORD; export DEVICE_PASSWORD")

HOST = os.environ.get("CAT8KV71", "192.168.89.71")     # the router
CA = os.environ.get("CA_BUNDLE", True)                 # a CA file to check the router's certificate; True = system CAs

s = requests.Session()                                 # one session for all calls
s.auth = (USER, PASSWORD)                              # basic auth, sent over HTTPS only
s.verify = CA                                          # never verify=False in production
s.headers["Accept"] = "application/yang-data+json"

try:
    r = s.get(f"https://{HOST}/restconf/data/Cisco-IOS-XE-native:native/hostname", timeout=10)
    if r.status_code == 401:                           # say what failed, never the password
        sys.exit(f"{HOST}: 401, check DEVICE_USERNAME / DEVICE_PASSWORD")
    r.raise_for_status()
    print(r.json())
except requests.exceptions.SSLError:                   # the certificate is not trusted
    sys.exit(f"{HOST}: certificate not trusted, set CA_BUNDLE to the CA file (3.5)")
except requests.exceptions.RequestException as e:      # timeout, refused, ...
    sys.exit(f"{HOST}: {type(e).__name__}")
