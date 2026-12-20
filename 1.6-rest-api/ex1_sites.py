"""1.6 exercise 1: read every page of devices and count how many are at each site. Fill in every ____ ."""
import os                                        # read the environment variables
import requests                                  # send HTTP requests

BASE = "http://127.0.0.1:8080"                   # the practice API
session = requests.Session()                     # one login for the whole script
login = {"username": os.environ["API_USER"], "password": os.environ["API_PASSWORD"]}
token = session.post(f"{BASE}/api/login", json=login, timeout=5).json()["token"]
session.headers["Authorization"] = f"Bearer {token}"

count = {}                                       # site -> number of devices
url = "/api/devices?per_page=____"                  # TODO 1: 4 devices per page

while url:                                       # until there is no next page
    data = session.get(BASE + url, timeout=5).json()
    for d in data["____"]:                      # TODO 2: the key that holds this page's devices
        count[d["site"]] = count.get(d["site"], 0) + 1   # one more for its site
    url = data["____"]                           # TODO 3: the key that holds the next page

print(count)                                     # {'MEL': 4, 'BNE': 4, 'SYD': 4}
