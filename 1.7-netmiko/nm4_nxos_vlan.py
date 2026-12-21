# Netmiko: VLAN 150, its SVI and port Ethernet1/8 on nx9K73 (show, config, save)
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
output = device.send_command("show vlan brief")
print(output)

# 3. Config: the same lines you would type after "configure terminal"
commands = [
    "feature interface-vlan",
    "vlan 150",
    "name PY_WEB",
    "interface Vlan150",
    "ip address 10.150.73.1/24",
    "no shutdown",
    "interface Ethernet1/8",
    "switchport",
    "switchport mode access",
    "switchport access vlan 150",
    "no shutdown",
]
output = device.send_config_set(commands)
print(output)

# 4. Show again: check the change
output = device.send_command("show vlan id 150")
print(output)
output = device.send_command("show ip interface brief")
print(output)

# 5. Save: running-config to startup-config
output = device.save_config()
print(output)

# 6. Log out
device.disconnect()
