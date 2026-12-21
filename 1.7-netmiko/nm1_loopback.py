# Netmiko: Loopback150 on cat8Kv71 (show, config, save)
import os
from netmiko import ConnectHandler

# 1. Log in to cat8Kv71 over SSH
device = ConnectHandler(
    device_type="cisco_xe",
    host="192.168.89.71",
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
)

# 2. Show: what is there now
output = device.send_command("show ip interface brief")
print(output)

# 3. Config: the same lines you would type after "configure terminal"
commands = [
    "interface Loopback150",
    "description made by Netmiko",
    "ip address 10.150.71.1 255.255.255.255",
]
output = device.send_config_set(commands)
print(output)

# 4. Show again: check the change
output = device.send_command("show running-config interface Loopback150")
print(output)

# 5. Save: running-config to startup-config
output = device.save_config()
print(output)

# 6. Log out
device.disconnect()
