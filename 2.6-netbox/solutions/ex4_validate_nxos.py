"""TODO 4: validate nx9K73 (already in NetBox): every IP NetBox has for it must be on the switch."""
import os

from netmiko import ConnectHandler

from nb import nb

device = nb.dcim.devices.get(name="nx9K73")
want = {f"{ip.assigned_object.name}: ip address {ip.address}" for ip in nb.ipam.ip_addresses.filter(device_id=device.id)}

switch = {"device_type": "cisco_nxos", "host": device.primary_ip4.address.split("/")[0],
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

missing = sorted(want - have)
print("VALID" if not missing else "NOT VALID, missing on the switch:")
for m in missing:
    print("  -", m)
