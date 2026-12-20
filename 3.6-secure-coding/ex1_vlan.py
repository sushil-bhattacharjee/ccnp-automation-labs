# Exercise 1: validate a VLAN request: id 2-1001 or 1006-4094, name letters/digits/_/- only, at most 32 characters
import re

NAME = re.compile(r"^[A-Za-z0-9_-]{1,____}$")          # TODO: the longest name allowed


def validate(vlan):
    errors = []
    vid = vlan.get("id")
    if not isinstance(vid, int) or not (2 <= vid <= 1001 or 1006 <= vid <= ____):   # TODO: the highest VLAN id
        errors.append(f"id {vid!r} not allowed")
    if not NAME.____(vlan.get("name", "")):            # TODO: the re method that checks from the start
        errors.append(f"name {vlan.get('name')!r} not allowed")
    return errors


for v in ({"id": 110, "name": "USERS"}, {"id": 1003, "name": "TEST"}, {"id": 120, "name": "VOICE; reload"}):
    print(v, validate(v) or "OK")
