"""1.6 all together: one small client with persistent login, re-login on 401, retry on 429, pagination and errors."""
import os                                        # read the environment variables
import time                                      # sleep (wait)
import requests                                  # send HTTP requests

BASE = "http://127.0.0.1:8080"                   # the practice API
session = requests.Session()                     # one login, kept for every request


def login():
    creds = {"username": os.environ["API_USER"], "password": os.environ["API_PASSWORD"]}
    r = session.post(f"{BASE}/api/login", json=creds, timeout=5)
    r.raise_for_status()                         # wrong password: stop here
    session.headers["Authorization"] = f"Bearer {r.json()['token']}"


def get(path):                                   # one GET with every rule from 1.6
    for attempt in range(3):                     # at most 3 tries
        r = session.get(BASE + path, timeout=5)
        if r.status_code == 401:                 # token expired: log in again, try again
            login()
            continue
        if r.status_code == 429:                 # rate-limited: wait, try again
            time.sleep(int(r.headers.get("Retry-After", 1)))
            continue
        r.raise_for_status()                     # any other error: stop with HTTPError
        return r.json()
    raise RuntimeError(f"gave up on {path}")     # still failing after 3 tries


def get_all(path):                               # every item from every page
    items = []
    while path:
        data = get(path)
        items += data["items"]
        path = data["next"]
    return items


try:
    devices = get_all("/api/devices?per_page=5")
    for d in devices:
        print(d["name"], d["site"], d["ip"])
    print("total:", len(devices))
except (requests.exceptions.RequestException, RuntimeError) as e:
    print("failed:", e)
