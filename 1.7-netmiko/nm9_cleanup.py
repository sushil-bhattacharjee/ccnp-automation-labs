# Netmiko: remove what nm1 to nm4 (and nc1 to nc4) made, then save
import os
from netmiko import ConnectHandler

# 1. cat8Kv71: OSPF 150 and Loopback150 (Gi4 keeps its IP: the lab uses it)
router = ConnectHandler(
    device_type="cisco_xe",
    host="192.168.89.71",
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
)
output = router.send_config_set(["no router ospf 150", "no interface Loopback150"])
print(output)

output = router.save_config()
print(output)

router.disconnect()

# 2. nx9K73: VLAN 150
switch = ConnectHandler(
    device_type="cisco_nxos",
    host="192.168.89.73",
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
)
output = switch.send_config_set(["no vlan 150"])
print(output)

output = switch.save_config()
print(output)

switch.disconnect()
