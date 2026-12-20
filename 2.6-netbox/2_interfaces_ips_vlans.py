"""Task 2: interfaces, IP addresses and a VLAN for cat8Kv72; the management IP becomes its primary IP."""
from nb import get_or_create, intended, nb

want = intended()
device = nb.dcim.devices.get(name=want["device"]["name"])

for i in want["interfaces"]:
    # the interface belongs to the device
    iface, _ = get_or_create(nb.dcim.interfaces, {"device_id": device.id, "name": i["name"]},
                             device=device.id, type=i["type"], description=i.get("description", ""))
    # the IP address belongs to the interface (assigned_object_type + assigned_object_id)
    ip = nb.ipam.ip_addresses.get(address=i["ip"])
    if not ip:
        ip = nb.ipam.ip_addresses.create(address=i["ip"], status="active",
                                         assigned_object_type="dcim.interface", assigned_object_id=iface.id)
    print(f"{iface.name:18} {ip.address}")
    if i["ip"] == want["device"]["mgmt_ip"]:
        device.primary_ip4 = ip.id          # change a field, then save() sends a PATCH
        device.save()

for v in want["vlans"]:
    vlan, new = get_or_create(nb.ipam.vlans, {"vid": v["vid"], "name": v["name"]}, status="active")
    print(f"VLAN {vlan.vid} {vlan.name}" + (" (new)" if new else ""))

print("primary IPv4:", nb.dcim.devices.get(device.id).primary_ip4)
