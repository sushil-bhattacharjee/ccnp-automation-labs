"""1.6 exercise 3: a token lasts 30 s. When a request gets 401, log in again and repeat it once. Fill in every ____ ."""
import os                                        # read the environment variables
import time                                      # sleep (wait)
import requests                                  # send HTTP requests

BASE = "http://127.0.0.1:8080/api"               # the practice API
session = requests.Session()


def login():
    creds = {"username": os.environ["API_USER"], "password": os.environ["API_PASSWORD"]}
    r = session.post(f"{BASE}/login", json=creds, timeout=5)
    session.headers["____"] = f"Bearer {r.json()['token']}"   # TODO 1: the header that carries the token
    print("logged in")


def get(url):
    r = session.get(url, timeout=5)
    if r.status_code == ____:                     # TODO 2: the "not logged in" status code
        ____()                                   # TODO 3: the function that logs in
        r = session.get(url, timeout=5)          # repeat the request once
    return r


print(get(f"{BASE}/devices/rtr01").status_code)  # 401 -> logs in -> 200
time.sleep(31)                                   # wait until the token has expired
print(get(f"{BASE}/devices/rtr02").status_code)  # 401 again -> logs in again -> 200
