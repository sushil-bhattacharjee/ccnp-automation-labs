# Netmiko: VLAN 150 on nx9K73 (show, config, save)
import os
from netmiko import ConnectHandler

# 1. Log in to nx9K73 over SSH
device = ConnectHandler(
    device_type="cisco_nxos",
    host="192.168.89.73",
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
)

# 2. Show: what is there now
print(device.send_command("show vlan brief"))

# 3. Config: the same lines you would type after "configure terminal"
commands = [
    "vlan 150",
    "name PY_WEB",
]
print(device.send_config_set(commands))

# 4. Show again: check the change
print(device.send_command("show vlan id 150"))

# 5. Save: running-config to startup-config
print(device.save_config())

# 6. Log out
device.disconnect()
