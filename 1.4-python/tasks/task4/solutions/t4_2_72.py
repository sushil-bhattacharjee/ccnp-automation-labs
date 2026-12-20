"""Task 4-2 (solution): show version parsed with TextFSM on cat8Kv72."""
import os                                        # read the environment variables
from netmiko import ConnectHandler               # SSH to network devices

device = {                                       # what Netmiko needs to log in
    "device_type": "cisco_xe",                   # the platform: IOS XE
    "host": os.environ["CAT8KV72"],              # cat8Kv72's IP
    "username": os.environ["DEVICE_USERNAME"],   # the username
    "password": os.environ["DEVICE_PASSWORD"],   # the password
}

conn = ConnectHandler(**device)                  # log in over SSH
output = conn.send_command("show version", use_textfsm=True)   # the same, parsed: a list with one dict
conn.disconnect()                                # log out

info = output[0]                                 # take the dict out of the list
print("hostname:", info["hostname"])             # e.g. cat8Kv72
print("version :", info["version"])              # e.g. 17.6.1a
print("serial  :", info["serial"][0])            # serial is a list: take the first
