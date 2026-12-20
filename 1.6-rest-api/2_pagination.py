"""1.6 example 2: the API sends 5 devices per page. Follow "next" until there are no more pages."""
import os                                        # read the environment variables
import requests                                  # send HTTP requests

BASE = "http://127.0.0.1:8080"                   # the practice API (next links start with /api/...)

session = requests.Session()                     # one login for the whole script
login = {"username": os.environ["API_USER"], "password": os.environ["API_PASSWORD"]}
token = session.post(f"{BASE}/api/login", json=login, timeout=5).json()["token"]
session.headers["Authorization"] = f"Bearer {token}"

devices = []                                     # every device, from every page
url = "/api/devices?per_page=5"                  # the first page

while url:                                       # stop when the API says there is no next page
    data = session.get(BASE + url, timeout=5).json()   # one page
    print("page", data["page"], "->", len(data["items"]), "devices")
    devices += data["items"]                     # add this page's devices to the list
    url = data["next"]                           # the next page, or None on the last page

print("total:", len(devices))                    # 12
