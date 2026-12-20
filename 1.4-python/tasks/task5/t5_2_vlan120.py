"""Task 5-2 (exercise): create VLAN 120 (PY_VOICE) on nx9K73. Fill in every ____ , then run it."""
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
    "vlan ____",                                # TODO 1: the VLAN id
    "name ____",                                # TODO 2: the VLAN name
]
output = conn.____(commands)          # TODO 3: the method that sends config lines
print(output)                                    # what the switch echoed

print(conn.send_command("show vlan id ____"))    # TODO 4: the VLAN id again
conn.disconnect()                                # log out
