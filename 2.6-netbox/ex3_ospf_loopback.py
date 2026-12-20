"""TODO 3: put Loopback1 of cat8Kv72 into OSPF, in the plugin and in the local config context.
Fill in every ____."""
from nb import get_or_create, nb

device = nb.dcim.devices.get(name="cat8Kv72")
iface = nb.dcim.interfaces.get(device_id=device.id, name="Loopback1")
routing = nb.plugins.routing
# TODO: the plugin endpoint of OSPF instances
inst = getattr(routing, "____").get(device_id=device.id)
area = getattr(routing, "ospf/area").get(area_id="0")
get_or_create(getattr(routing, "ospf/interface"), {"interface_id": iface.id}, instance=inst.id, area=area.id,
              # TODO: a loopback sends no hellos: True or False?
              interface=iface.id, passive=____)

ctx = device.local_context_data
if "Loopback1" not in ctx["ospf"]["interfaces"]:
    ctx["ospf"]["interfaces"].append("Loopback1")
# TODO: the field that holds the device's own context
device.____ = ctx
device.save()
print("OSPF interfaces:", nb.dcim.devices.get(device.id).config_context["ospf"]["interfaces"])
