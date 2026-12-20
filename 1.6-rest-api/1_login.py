"""1.6 example 1: log in once, then reuse the token for every request (persistent authentication)."""
import os                                        # read the environment variables
import requests                                  # send HTTP requests

BASE = "http://127.0.0.1:8080/api"               # the practice API

session = requests.Session()                     # one Session = one login, kept for every request

login = {
    "username": os.environ["API_USER"],          # netops
    "password": os.environ["API_PASSWORD"],      # lab123
}
r = session.post(f"{BASE}/login", json=login, timeout=5)   # step 1: send the username and password
print("login:", r.status_code)                   # 200 = logged in

token = r.json()["token"]                        # the API gives back a token
session.headers["Authorization"] = f"Bearer {token}"   # step 2: the Session sends it on every request from now on

r = session.get(f"{BASE}/devices", timeout=5)    # step 3: no username or password needed any more
print("devices:", r.status_code)                 # 200 = the token worked
print(r.json()["items"][0])                      # the first device
