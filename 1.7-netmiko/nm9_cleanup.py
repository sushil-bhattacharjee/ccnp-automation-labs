# Netmiko: remove what nm1 to nm5, vrf_ospf.py (and nc1 to nc4) made, then save
import os
from netmiko import ConnectHandler

# 1. cat8Kv71: OSPF 150, Loopback150, OSPF 151 in the VRF and Loopback104 (Gi4 keeps its IP: the lab uses it)
router = ConnectHandler(
    device_type="cisco_xe",
    host="192.168.89.71",
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
)
output = router.send_config_set([
    "no router ospf 150",
    "no interface Loopback150",
    "no router ospf 151 vrf Devnet_VRF10",
    "no interface Loopback104",
    "interface GigabitEthernet4",
    "no ip ospf 151 area 0",
    "no ip ospf network point-to-point",
])
print(output)

output = router.save_config()
print(output)

router.disconnect()

# 2. cat8Kv72: OSPF 151 in the VRF and Loopback104
router = ConnectHandler(
    device_type="cisco_xe",
    host="192.168.89.72",
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
)
output = router.send_config_set([
    "no router ospf 151 vrf Devnet_VRF10",
    "no interface Loopback104",
    "interface GigabitEthernet4",
    "no ip ospf 151 area 0",
    "no ip ospf network point-to-point",
])
print(output)

output = router.save_config()
print(output)

router.disconnect()

# 3. nx9K73: VLAN 150, its SVI and port Ethernet1/8
switch = ConnectHandler(
    device_type="cisco_nxos",
    host="192.168.89.73",
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
)
output = switch.send_config_set(["no interface Vlan150", "default interface Ethernet1/8", "no vlan 150"])
print(output)

output = switch.save_config()
print(output)

switch.disconnect()
