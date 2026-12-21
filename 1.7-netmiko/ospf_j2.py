# Netmiko + Jinja2: OSPF 150 again, Gi5 in area 0 as point-to-point, on cat8Kv71 and cat8Kv72
# (Gi5 addresses 10.71.72.71/.72 are already set by the Gi5 step)
import warnings
warnings.filterwarnings("ignore", category=UserWarning)   # Genie's pkg_resources warning

import os
from jinja2 import Environment, FileSystemLoader
from netmiko import ConnectHandler

# 1. The values: one row per router
routers = [
    {"mgmt_ip": "192.168.89.71", "router_id": "10.150.71.1"},
    {"mgmt_ip": "192.168.89.72", "router_id": "10.150.71.2"},
]

# 2. Load ospf.j2 from this folder
env = Environment(loader=FileSystemLoader("."))
template = env.get_template("ospf.j2")

for router in routers:
    # 3. Fill in the blanks
    config = template.render(router)
    print(config)

    # 4. Log in, push, check, save
    device = ConnectHandler(
        device_type="cisco_xe",
        host=router["mgmt_ip"],
        username=os.environ["DEVICE_USERNAME"],
        password=os.environ["DEVICE_PASSWORD"],
    )
    output = device.send_config_set(config.splitlines())
    print(output)
    output = device.send_command("show ip ospf interface brief")
    print(output)
    output = device.save_config()
    print(output)
    device.disconnect()
