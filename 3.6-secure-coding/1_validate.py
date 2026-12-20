# Task 1: check every input before it goes into a payload or a CLI command
import ipaddress                                       # checks IP addresses for you
import re                                              # patterns for names

INTERFACE = re.compile(r"^(GigabitEthernet|Loopback)\d+(/\d+)*$")   # an allowlist: only these shapes are accepted


def validate(change):                                  # change = what the user asked for (a dictionary)
    errors = []                                        # collect every problem, not just the first
    if not INTERFACE.match(change.get("interface", "")):
        errors.append(f"interface {change.get('interface')!r} is not allowed")
    try:
        ipaddress.ip_address(change.get("router_id", ""))   # raises ValueError if it is not an IP address
    except ValueError:
        errors.append(f"router_id {change.get('router_id')!r} is not an IP address")
    pid = change.get("process_id")
    if not isinstance(pid, int) or not 1 <= pid <= 65535:   # the type AND the range
        errors.append(f"process_id {pid!r} must be a number from 1 to 65535")
    return errors                                      # empty list = valid


good = {"interface": "GigabitEthernet4", "router_id": "10.71.72.71", "process_id": 104}
bad = {"interface": "GigabitEthernet4\nno router ospf 104",   # an extra CLI line hidden in the input
       "router_id": "10.71.72.300", "process_id": "104"}

for change in (good, bad):
    errors = validate(change)
    print("OK" if not errors else "REJECTED")          # only a valid change is sent to the device
    for e in errors:
        print("  -", e)
