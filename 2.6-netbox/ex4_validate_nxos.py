"""TODO 4: validate nx9K73 (already in NetBox): every IP NetBox has for it must be on the switch.
Fill in every ____."""
import os

from netmiko import ConnectHandler

from nb import nb

device = nb.dcim.devices.get(name="nx9K73")
# TODO: the method that returns many objects
want = {f"{ip.assigned_object.name}: ip address {ip.address}" for ip in nb.ipam.ip_addresses.____(device_id=device.id)}

# TODO: Netmiko's name for NX-OS
switch = {"device_type": "____", "host": device.primary_ip4.address.split("/")[0],
          "username": os.environ.get("DEVICE_USERNAME", "expert"), "password": os.environ["DEVICE_PASSWORD"]}
with ConnectHandler(**switch) as conn:
    out = conn.send_command("show running-config | include interface|ip address")

have, current = set(), None
for line in out.splitlines():
    line = line.strip()
    if line.startswith("interface "):
        current = line.split()[1]
    elif line.startswith("ip address ") and current:
        # NX-OS writes the interface name in full (Ethernet1/2, loopback0): NetBox should use the same names
        have.add(f"{current}: {line.split(' secondary')[0]}")

# TODO: in NetBox but not on the switch
missing = sorted(____)
print("VALID" if not missing else "NOT VALID, missing on the switch:")
for m in missing:
    print("  -", m)
