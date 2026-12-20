"""Task 3: OSPF for cat8Kv72, two ways.

A) netbox-routing plugin: real OSPF objects (instance, area, OSPF interfaces) at /api/plugins/routing/ospf/...
B) config context: free JSON. One context for every router (shared settings) + local context on the device.
"""
from nb import get_or_create, intended, nb

want = intended()
o = want["ospf"]
device = nb.dcim.devices.get(name=want["device"]["name"])

# A) the plugin's endpoints have a "/" in their name, so ask for them with getattr()
routing = nb.plugins.routing
instances, areas, ospf_ifaces = (getattr(routing, "ospf/instance"), getattr(routing, "ospf/area"),
                                 getattr(routing, "ospf/interface"))
inst, _ = get_or_create(instances, {"device_id": device.id, "process_id": o["process_id"]},
                        device=device.id, name=f"{device.name}-ospf{o['process_id']}", router_id=o["router_id"])
area, _ = get_or_create(areas, {"area_id": o["area"]}, area_type="backbone" if o["area"] in ("0", "0.0.0.0") else "standard")
for name in o["interfaces"]:
    iface = nb.dcim.interfaces.get(device_id=device.id, name=name)
    get_or_create(ospf_ifaces, {"interface_id": iface.id}, instance=inst.id, area=area.id, interface=iface.id)
print(f"plugin: {inst.name} router-id {inst.router_id}, area {area.area_id}, interfaces {o['interfaces']}")

# B) config context: shared OSPF settings for every device with the role "router" ...
role = nb.dcim.device_roles.get(slug="router")
get_or_create(nb.extras.config_contexts, {"name": "ospf-routers"}, weight=1000, roles=[role.id],
              data={"ospf": {"process_id": o["process_id"], "area": o["area"], "log_adjacency_changes": True}})
# ... and what only this device has, as its local context
device.local_context_data = {"ospf": {"router_id": o["router_id"], "interfaces": o["interfaces"]}}
device.save()

# NetBox merges both into config_context
print("config_context:", nb.dcim.devices.get(device.id).config_context)
