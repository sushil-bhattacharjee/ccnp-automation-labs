"""Task 5-2 (solution): create VLAN 120 (PY_VOICE) on nx9K73."""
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
    "vlan 120",                                 # vlan 120
    "name PY_VOICE",                             # name PY_VOICE
]
output = conn.send_config_set(commands)          # config mode, send the lines, leave config mode
print(output)                                    # what the switch echoed

print(conn.send_command("show vlan id 120"))    # read it back
conn.disconnect()                                # log out
