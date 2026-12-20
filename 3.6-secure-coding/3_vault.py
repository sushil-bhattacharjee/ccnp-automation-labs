# Task 3: read the device login from HashiCorp Vault (KV version 2) instead of the environment
import os                                              # read environment variables
import sys                                             # stop with a clear message
import hvac                                            # pip install hvac: the Vault client

client = hvac.Client(url=os.environ["VAULT_ADDR"],     # e.g. https://vault.lab:8200
                     token=os.environ["VAULT_TOKEN"])  # a short-lived token (in a pipeline: from AppRole or JWT login)
if not client.is_authenticated():                      # token wrong or expired
    sys.exit("Vault: not authenticated")

secret = client.secrets.kv.v2.read_secret_version(     # KV v2: the API path is secret/data/lab/devices
    mount_point="secret",                              # where the KV engine is mounted
    path="lab/devices",                                # the secret inside it
    raise_on_deleted_version=True)
login = secret["data"]["data"]                         # KV v2 wraps the values twice: data -> data
print("got keys:", sorted(login))                      # print the KEYS, never the values
print("version:", secret["data"]["metadata"]["version"])   # which version of the secret you read
# use login["username"], login["password"] in requests / Netmiko, as in Task 2
