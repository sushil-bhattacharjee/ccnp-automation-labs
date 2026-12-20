"""TODO 3: put Loopback1 of cat8Kv72 into OSPF, in the plugin and in the local config context."""
from nb import get_or_create, nb

device = nb.dcim.devices.get(name="cat8Kv72")
iface = nb.dcim.interfaces.get(device_id=device.id, name="Loopback1")
routing = nb.plugins.routing
inst = getattr(routing, "ospf/instance").get(device_id=device.id)
area = getattr(routing, "ospf/area").get(area_id="0")
get_or_create(getattr(routing, "ospf/interface"), {"interface_id": iface.id}, instance=inst.id, area=area.id,
              interface=iface.id, passive=True)

ctx = device.local_context_data
if "Loopback1" not in ctx["ospf"]["interfaces"]:
    ctx["ospf"]["interfaces"].append("Loopback1")
device.local_context_data = ctx
device.save()
print("OSPF interfaces:", nb.dcim.devices.get(device.id).config_context["ospf"]["interfaces"])
