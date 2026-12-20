"""Task 4-1: show version as plain text on cat8Kv71."""
import os                                        # read the environment variables
from netmiko import ConnectHandler               # SSH to network devices

device = {                                       # what Netmiko needs to log in
    "device_type": "cisco_xe",                   # the platform: IOS XE
    "host": os.environ["CAT8KV71"],              # cat8Kv71's IP
    "username": os.environ["DEVICE_USERNAME"],   # the username
    "password": os.environ["DEVICE_PASSWORD"],   # the password
}

conn = ConnectHandler(**device)                  # log in over SSH
output = conn.send_command("show version")      # run a show command: plain text back
conn.disconnect()                                # log out

print(output)                                    # many lines of text
