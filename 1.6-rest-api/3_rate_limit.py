"""1.6 example 3: the API allows 5 requests per 10 seconds. On 429, wait as long as it says (Retry-After), then try again."""
import os                                        # read the environment variables
import time                                      # sleep (wait)
import requests                                  # send HTTP requests

BASE = "http://127.0.0.1:8080/api"               # the practice API

session = requests.Session()                     # one login for the whole script
login = {"username": os.environ["API_USER"], "password": os.environ["API_PASSWORD"]}
token = session.post(f"{BASE}/login", json=login, timeout=5).json()["token"]
session.headers["Authorization"] = f"Bearer {token}"


def get(url):                                    # GET, but wait and retry when rate-limited
    for attempt in range(3):                     # at most 3 tries
        r = session.get(url, timeout=5)
        if r.status_code != 429:                 # not rate-limited: done
            return r
        wait = int(r.headers.get("Retry-After", 1))   # how long the API wants us to wait
        print(f"  429 too many requests: waiting {wait} s")
        time.sleep(wait)                         # wait, then the loop tries again
    return r                                     # still 429 after 3 tries: give it back as it is


for n in range(1, 8):                            # 7 requests in a row: more than the limit of 5
    r = get(f"{BASE}/devices/rtr0{n}")
    print(n, r.status_code, r.json()["name"])
