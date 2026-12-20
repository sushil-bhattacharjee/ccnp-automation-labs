"""Step 6: build the NX-OS VLAN config from a Jinja2 template, push it with Netmiko, then check it.

  python3 03_vlans_netmiko.py --dry-run      only print the config
  python3 03_vlans_netmiko.py                push it and check
"""
import sys                                           # read --dry-run
import yaml                                       # read device_config.yml
from jinja2 import Template, StrictUndefined         # templates: text with {{ variables }}
from netmiko import ConnectHandler                   # SSH to network devices
from autocor.creds import lab_credentials            # DEVICE_USERNAME / DEVICE_PASSWORD

dry_run = "--dry-run" in sys.argv                    # True if you typed --dry-run
device_config = yaml.safe_load(open("device_config.yml"))    # what we want on the devices
text = open("templates/nxos_vlans.j2").read()        # the template file as text
# no blank lines; a typo fails loudly
template = Template(text, trim_blocks=True, lstrip_blocks=True, undefined=StrictUndefined)

# name = "nx9K73", sw = {"host": ..., "vlans": [...]}
for name, sw in device_config["switches"].items():
    # fill the template: "vlan 110\n  name PY_USERS\n..."
    config = template.render(vlans=sw["vlans"])
    print(f"--- {name}")                             # which switch
    print(config)                                    # the config we will send
    if dry_run:                                      # dry run: stop here
        continue                                     # next switch

    user, password = lab_credentials()               # username and password
    # SSH in
    conn = ConnectHandler(device_type="cisco_nxos", host=sw["host"], username=user, password=password)
    # config mode, send the lines, leave config mode
    conn.send_config_set(config.splitlines())
    rows = conn.send_command("show vlan brief", use_textfsm=True)   # read it back: a list of dicts
    conn.disconnect()                                # close the SSH session

    found = {}                                       # vlan id -> name, as the switch shows it now
    for row in rows:                                 # one row per VLAN
        found[row["vlan_id"]] = row["vlan_name"]     # e.g. found["110"] = "PY_USERS"
    for v in sw["vlans"]:                            # every VLAN we wanted
        # there, with the right name? (ids come back as text)
        if found.get(str(v["id"])) == v["name"]:
            print("OK      vlan", v["id"], v["name"])
        else:                                        # missing, or a different name
            print("MISSING vlan", v["id"], v["name"])
