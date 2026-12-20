"""TODO 2: a prefix for loopbacks; give Loopback1 of cat8Kv72 the next free address in it."""
from nb import get_or_create, nb

prefix, _ = get_or_create(nb.ipam.prefixes, {"prefix": "10.0.99.0/24"}, status="active", description="loopbacks")
device = nb.dcim.devices.get(name="cat8Kv72")
iface, _ = get_or_create(nb.dcim.interfaces, {"device_id": device.id, "name": "Loopback1"}, device=device.id, type="virtual")

ip = prefix.available_ips.create({"status": "active"})        # the next free IP of the prefix
ip.assigned_object_type = "dcim.interface"
ip.assigned_object_id = iface.id
ip.save()
print(f"{iface.name} of {device.name} gets {ip.address}")
