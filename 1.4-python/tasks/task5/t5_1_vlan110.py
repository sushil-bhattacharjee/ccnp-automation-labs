"""Task 5-1: create VLAN 110 (PY_USERS) on nx9K73."""
import os                                        # read the environment variables
from netmiko import ConnectHandler               # SSH to network devices

device = {                                       # what Netmiko needs to log in
    "device_type": "cisco_nxos",                 # the platform: NX-OS
    "host": os.environ["NX9K73"],                # nx9K73's IP
    "username": os.environ["DEVICE_USERNAME"],   # the username
    "password": os.environ["DEVICE_PASSWORD"],   # the password
}

conn = ConnectHandler(**device)                  # log in over SSH
commands = [                                     # the CLI lines, in order
    "vlan 110",                                 # vlan 110
    "name PY_USERS",                             # name PY_USERS
]
output = conn.send_config_set(commands)          # config mode, send the lines, leave config mode
print(output)                                    # what the switch echoed

print(conn.send_command("show vlan id 110"))    # read it back
conn.disconnect()                                # log out
