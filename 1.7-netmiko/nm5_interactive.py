# Netmiko: type commands at the router prompt yourself (quit to leave)
# For cat8Kv71 change device_type to "cisco_xe", host to "192.168.89.71" and send_command to send_command_timing
import warnings
warnings.filterwarnings("ignore", category=UserWarning)   # Genie's pkg_resources warning

import os
from netmiko import ConnectHandler

# 1. Log in to nx9K73 over SSH
device = {
    "device_type": "cisco_nxos",
    "host": "192.168.89.73",
    "username": os.environ["DEVICE_USERNAME"],
    "password": os.environ["DEVICE_PASSWORD"],
}
net_connect = ConnectHandler(**device)

# 2. Ask for a command, send it, print the answer, until you type quit
while True:
    prompt = net_connect.find_prompt()
    command = input(prompt + " ")
    if command == "quit":
        net_connect.disconnect()
        print("Disconnected!")
        break
    output = net_connect.send_command(command)
    print(output)
