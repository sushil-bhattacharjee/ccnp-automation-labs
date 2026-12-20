# Exercise 2: read API_TOKEN from the environment; if it is missing, stop with a message that shows no secret
import os
import sys

token = os.environ.get("API_TOKEN")                    # read it without a KeyError when missing
if not token:
    sys.exit("API_TOKEN not set: read -rsp 'Token: ' API_TOKEN; export API_TOKEN")   # stop the script with this message
print("token loaded:", len(token), "characters")       # the length is fine to print, the token is not
