"""Task 5 (optional): both VLANs in one script, then check them."""
import os                                        # read the environment variables
from netmiko import ConnectHandler               # SSH to network devices

device = {                                       # what Netmiko needs to log in
    "device_type": "cisco_nxos",                 # the platform: NX-OS
    "host": os.environ["NX9K73"],                # nx9K73's IP
    "username": os.environ["DEVICE_USERNAME"],   # the username
    "password": os.environ["DEVICE_PASSWORD"],   # the password
}

conn = ConnectHandler(**device)                  # log in over SSH
vlans = [                                        # the VLANs we want
    {"id": 110, "name": "PY_USERS"},
    {"id": 120, "name": "PY_VOICE"},
]

commands = []                                    # build the CLI lines
for v in vlans:                                  # one VLAN at a time
    commands.append(f"vlan {v['id']}")           # vlan 110
    commands.append(f"name {v['name']}")         # name PY_USERS
conn.send_config_set(commands)                   # send them all

rows = conn.send_command("show vlan brief", use_textfsm=True)   # read back: a list of dicts
conn.disconnect()                                # log out
for row in rows:                                 # one row per VLAN on the switch
    if row["vlan_id"] in ("110", "120"):         # only ours
        print("OK", row["vlan_id"], row["vlan_name"])
