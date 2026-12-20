"""Task 1: add cat8Kv72 to NetBox (site, manufacturer, device type, role, platform, device)."""
from nb import get_or_create, intended, nb, slug

d = intended()["device"]

# a device needs these four objects first: where it is, who made it, what model, what job it has
site, _ = get_or_create(nb.dcim.sites, {"name": d["site"], "slug": slug(d["site"])})
maker, _ = get_or_create(nb.dcim.manufacturers, {"name": d["manufacturer"], "slug": slug(d["manufacturer"])})
dtype, _ = get_or_create(nb.dcim.device_types, {"model": d["device_type"], "slug": slug(d["device_type"])},
                         manufacturer=maker.id)
role, _ = get_or_create(nb.dcim.device_roles, {"name": d["role"], "slug": slug(d["role"])})
platform, _ = get_or_create(nb.dcim.platforms, {"name": d["platform"], "slug": slug(d["platform"])})

device, new = get_or_create(nb.dcim.devices, {"name": d["name"]},
                            site=site.id, device_type=dtype.id, role=role.id, platform=platform.id, status="active")
print(("created " if new else "already there: ") + f"{device.name} (id {device.id})")

# read it back: every device in the site
for dev in nb.dcim.devices.filter(site=slug(d["site"])):
    print(f"  {dev.name:10} {dev.device_type} {dev.role} {dev.status}")
