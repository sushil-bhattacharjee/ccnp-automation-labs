# Exercise 2: read API_TOKEN from the environment; if it is missing, stop with a message that shows no secret
import os
import sys

token = os.environ.____("API_TOKEN")                   # TODO: read it without a KeyError when missing
if not token:
    sys.____("API_TOKEN not set: read -rsp 'Token: ' API_TOKEN; export API_TOKEN")   # TODO: stop the script with this message
print("token loaded:", len(token), "characters")       # the length is fine to print, the token is not
