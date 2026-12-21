# Netmiko + Jinja2: OSPF 150 on Gi4 between cat8Kv71 and cat8Kv72
import os
from jinja2 import Environment, FileSystemLoader
from netmiko import ConnectHandler

# 1. The values: one row per router
routers = [
    {"host": "192.168.89.71", "peer": "cat8Kv72",
     "ip": "10.71.72.71", "loopback": "10.150.71.1"},
    {"host": "192.168.89.72", "peer": "cat8Kv71",
     "ip": "10.71.72.72", "loopback": "10.150.72.1"},
]

# 2. Load ospf.j2 from this folder
env = Environment(loader=FileSystemLoader("."))
template = env.get_template("ospf.j2")

for router in routers:
    # 3. Fill in the blanks
    config = template.render(router)
    print(config)

    # 4. Log in, push, save
    device = ConnectHandler(
        device_type="cisco_xe",
        host=router["host"],
        username=os.environ["DEVICE_USERNAME"],
        password=os.environ["DEVICE_PASSWORD"],
    )
    output = device.send_config_set(config.splitlines())
    print(output)
    output = device.save_config()
    print(output)
    device.disconnect()

# 5. Check: show ip ospf neighbor on cat8Kv71 (state FULL on Gi4)
device = ConnectHandler(
    device_type="cisco_xe",
    host="192.168.89.71",
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
)
output = device.send_command("show ip ospf neighbor", use_textfsm=True)
print(output)
device.disconnect()
