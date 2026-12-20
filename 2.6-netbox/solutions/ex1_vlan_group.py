"""TODO 1: a VLAN group with the range 700-799, then let NetBox pick the next free VLAN ID."""
from nb import get_or_create, nb

group, _ = get_or_create(nb.ipam.vlan_groups, {"name": "ccnp-vlans", "slug": "ccnp-vlans"}, vid_ranges=[[700, 799]])
print("free in the group:", len(group.available_vlans.list()))

vlan = group.available_vlans.create({"name": "TODO-1"})     # NetBox picks the lowest free VID
print(f"new VLAN {vlan.vid} {vlan.name} in {group.name}")
