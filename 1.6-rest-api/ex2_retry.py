"""1.6 exercise 2: make get() wait and retry when the API answers 429. Fill in every ____ ."""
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
        if r.status_code == ____:                 # TODO 1: the "too many requests" status code
            wait = int(r.headers.get("____", 1))   # TODO 2: the header that says how long to wait
            print("waiting", wait, "s")
            time.____(wait)                     # TODO 3: the function that waits
            continue
        return r
    return r


for n in range(1, 10):                           # 9 requests: some will hit the limit
    print(n, get(f"{BASE}/devices/rtr0{n}").status_code)
