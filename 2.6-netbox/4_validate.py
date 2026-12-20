"""Task 4: validate the source of truth: render the intended config from NetBox with Jinja2, read the
real config from the router, and list every line that is missing on the router."""
import ipaddress
import os

from jinja2 import Environment, FileSystemLoader
from netmiko import ConnectHandler

from nb import intended, nb

name = intended()["device"]["name"]
device = nb.dcim.devices.get(name=name)

# 1. NetBox data -> plain Python for the template
interfaces = []
for ip in nb.ipam.ip_addresses.filter(device_id=device.id):
    net = ipaddress.ip_interface(ip.address)
    interfaces.append({"name": ip.assigned_object.name, "ip": str(net.ip), "mask": str(net.netmask)})
ctx = device.config_context["ospf"]                     # merged config context (Task 3 B)
ospf = {"process_id": ctx["process_id"], "router_id": ctx["router_id"], "area": ctx["area"],
        "networks": [i for i in interfaces if i["name"] in ctx["interfaces"]]}

# 2. render the intended configuration
env = Environment(loader=FileSystemLoader("templates"), trim_blocks=True, lstrip_blocks=True)
intended_cfg = env.get_template("ios_xe.j2").render(interfaces=interfaces, ospf=ospf)
print("----- intended (from NetBox) -----\n" + intended_cfg)

# 3. the real configuration (primary IP from NetBox, login from the environment)
router = {"device_type": "cisco_xe", "host": device.primary_ip4.address.split("/")[0],
          "username": os.environ.get("DEVICE_USERNAME", "expert"), "password": os.environ["DEVICE_PASSWORD"]}
with ConnectHandler(**router) as conn:
    running = conn.send_command("show running-config")

# 4. compare: every intended line must be in the running config
have = {line.strip() for line in running.splitlines()}
missing = [line.strip() for line in intended_cfg.splitlines() if line.strip() and line.strip() not in have]
if missing:
    print("NOT VALID: missing on", name)
    for line in missing:
        print("  -", line)
else:
    print(f"VALID: {name} matches NetBox")
