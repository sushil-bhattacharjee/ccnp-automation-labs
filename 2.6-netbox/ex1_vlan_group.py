"""TODO 1: a VLAN group with the range 700-799, then let NetBox pick the next free VLAN ID.
Fill in every ____."""
from nb import get_or_create, nb

# TODO: the last VID of the range 700-799
group, _ = get_or_create(nb.ipam.vlan_groups, {"name": "ccnp-vlans", "slug": "ccnp-vlans"}, vid_ranges=[[700, ____]])
# TODO: the free VLAN IDs of the group
print("free in the group:", len(group.____.list()))

# TODO: the method that makes a new one
vlan = group.available_vlans.____({"name": "TODO-1"})     # NetBox picks the lowest free VID
print(f"new VLAN {vlan.vid} {vlan.name} in {group.name}")
