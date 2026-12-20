"""TODO 2: a prefix for loopbacks; give Loopback1 of cat8Kv72 the next free address in it.
Fill in every ____."""
from nb import get_or_create, nb

prefix, _ = get_or_create(nb.ipam.prefixes, {"prefix": "10.0.99.0/24"}, status="active", description="loopbacks")
device = nb.dcim.devices.get(name="cat8Kv72")
iface, _ = get_or_create(nb.dcim.interfaces, {"device_id": device.id, "name": "Loopback1"}, device=device.id, type="virtual")

# TODO: the next free IP of the prefix
ip = prefix.____.create({"status": "active"})        # the next free IP of the prefix
# TODO: <app>.<model> of an interface
ip.assigned_object_type = "____"
ip.assigned_object_id = iface.id
# TODO: send the change to NetBox
ip.____()
print(f"{iface.name} of {device.name} gets {ip.address}")
