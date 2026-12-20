# Exercise 3: the secret is at secret/ccnp/cat8kv72 (KV v2). Read it and print only its keys.
import os
import hvac

client = hvac.Client(url=os.environ["VAULT_ADDR"], token=os.environ["VAULT_TOKEN"])
s = client.secrets.kv.v2.read_secret_version(mount_point="secret", path="ccnp/cat8kv72",   # mount point and path
                                             raise_on_deleted_version=True)
print(sorted(s["data"]["data"]))                         # the key that holds the values
