"""1.6 exercise 2 (solution): make get() wait and retry when the API answers 429."""
import os                                        # read the environment variables
import time                                      # sleep (wait)
import requests                                  # send HTTP requests

BASE = "http://127.0.0.1:8080/api"               # the practice API
session = requests.Session()
login = {"username": os.environ["API_USER"], "password": os.environ["API_PASSWORD"]}
token = session.post(f"{BASE}/login", json=login, timeout=5).json()["token"]
session.headers["Authorization"] = f"Bearer {token}"


def get(url):
    for attempt in range(3):                     # at most 3 tries
        r = session.get(url, timeout=5)
        if r.status_code == 429:                 # too many requests
            wait = int(r.headers.get("Retry-After", 1))   # seconds the API asks us to wait
            print("waiting", wait, "s")
            time.sleep(wait)                     # wait, then try again
            continue
        return r
    return r


for n in range(1, 10):                           # 9 requests: some will hit the limit
    print(n, get(f"{BASE}/devices/rtr0{n}").status_code)
