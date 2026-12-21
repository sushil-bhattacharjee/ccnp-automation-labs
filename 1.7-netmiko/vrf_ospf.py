# Netmiko + Jinja2 + YAML: Loopback104 and Gi4 in the VRF Devnet_VRF10, OSPF 151, on cat8Kv71 and cat8Kv72
import warnings
warnings.filterwarnings("ignore", category=UserWarning)   # Genie's pkg_resources warning

import os
import yaml
from jinja2 import Template
from netmiko import ConnectHandler

# 1. The values: from routers.yaml
routers = yaml.safe_load(open("routers.yaml"))["routers"]

# 2. The template: from vrf_ospf.j2
template = Template(open("vrf_ospf.j2").read())

for router in routers:
    # 3. Fill in the blanks
    config = template.render(router)
    print(config)

    # 4. Log in, push, save
    device = ConnectHandler(
        device_type="cisco_xe",
        host=router["mgmt_ip"],
        username=os.environ["DEVICE_USERNAME"],
        password=os.environ["DEVICE_PASSWORD"],
    )
    output = device.send_config_set(config.splitlines())
    print(output)
    output = device.save_config()
    print(output)
    device.disconnect()

# 5. Check both routers, after both are configured
for router in routers:
    device = ConnectHandler(
        device_type="cisco_xe",
        host=router["mgmt_ip"],
        username=os.environ["DEVICE_USERNAME"],
        password=os.environ["DEVICE_PASSWORD"],
    )
    print("!===== " + router["mgmt_ip"] + " =====")
    output = device.send_command("show ip ospf 151 neighbor")
    print(output)
    output = device.send_command("show ip route vrf Devnet_VRF10 ospf")
    print(output)
    device.disconnect()
