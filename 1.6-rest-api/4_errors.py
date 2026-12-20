"""1.6 example 4: error handling. Check the status, catch network errors, and log in again when the token expires."""
import os                                        # read the environment variables
import requests                                  # send HTTP requests

BASE = "http://127.0.0.1:8080/api"               # the practice API
session = requests.Session()                     # one login, kept


def login():                                     # log in and keep the token in the Session
    creds = {"username": os.environ["API_USER"], "password": os.environ["API_PASSWORD"]}
    r = session.post(f"{BASE}/login", json=creds, timeout=5)
    r.raise_for_status()                         # 401 here = wrong password: stop with an error
    session.headers["Authorization"] = f"Bearer {r.json()['token']}"


def get(url):
    try:
        r = session.get(url, timeout=5)          # timeout: never wait forever
        if r.status_code == 401:                 # token missing or expired
            login()                              # log in again ...
            r = session.get(url, timeout=5)      # ... and repeat the request once
        r.raise_for_status()                     # 4xx/5xx -> HTTPError
        return r.json()
    except requests.exceptions.HTTPError as e:   # the API answered with an error
        print("API error:", e.response.status_code, e.response.json()["error"])
    except requests.exceptions.ConnectionError:  # nothing listening, wrong address
        print("cannot connect: is mock_api.py running?")
    except requests.exceptions.Timeout:          # no answer in 5 s
        print("no answer in 5 s")
    return None                                  # something went wrong


print(get(f"{BASE}/devices/rtr01"))              # no token yet: 401 -> login() -> works
print(get(f"{BASE}/devices/rtr99"))              # does not exist: 404, handled
print(get("http://127.0.0.1:9999/api/devices"))  # nothing there: ConnectionError, handled
