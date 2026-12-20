"""Read the lab username and password from the terminal (never write them in a script)."""
import os                                         # os reads environment variables


def lab_credentials():                            # every script calls this one function
    user = os.environ.get("DEVICE_USERNAME")             # what you set with: export DEVICE_USERNAME=...
    password = os.environ.get("DEVICE_PASSWORD")         # what you set with: export DEVICE_PASSWORD=...
    if not user or not password:                  # one of them missing in this terminal?
        raise SystemExit("Set DEVICE_USERNAME and DEVICE_PASSWORD first (Step 1)")   # stop with a clear message
    # give both back: user, password = lab_credentials()
    return user, password
