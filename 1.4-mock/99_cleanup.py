"""Step 8: remove what the lab created: loopback, ACL, OSPF on Gi4, OSPF (the reverse order), then the VLANs."""
import requests                                      # RESTCONF DELETE requests
import urllib3                                       # the library under requests
import yaml                                       # read device_config.yml
from netmiko import ConnectHandler                   # SSH, for the VLANs
from autocor.creds import lab_credentials            # DEVICE_USERNAME / DEVICE_PASSWORD

urllib3.disable_warnings()                           # lab routers use self-signed certificates
user, password = lab_credentials()                   # username and password
device_config = yaml.safe_load(open("device_config.yml"))    # what the lab created
headers = {"Accept": "application/yang-data+json"}   # RESTCONF answers in JSON

for name, router in device_config["routers"].items():    # every router
    # every URL starts like this
    base = f"https://{router['host']}/restconf/data/Cisco-IOS-XE-native:native"
    # REVERSE order: the loopback uses the ACL and OSPF, so it goes first
    urls = [
        # interface Loopback140
        f"{base}/interface/Loopback={router['loopback']}",
        f"{base}/ip/access-list/Cisco-IOS-XE-acl:extended={device_config['acl']['name']}",   # the ACL
        # Gi4: ip ospf 104 area 0 (only the OSPF part: the IP address on Gi4 stays)
        f"{base}/interface/GigabitEthernet={device_config['ospf']['interface']}/ip/Cisco-IOS-XE-ospf:router-ospf",
        # router ospf 104 (last: the interfaces must leave it first)
        f"{base}/router/Cisco-IOS-XE-ospf:router-ospf/ospf/process-id={device_config['ospf']['process_id']}",
    ]
    for url in urls:                                 # one DELETE each
        # send it
        r = requests.delete(url, headers=headers, auth=(user, password), verify=False, timeout=15)
        # 204 = deleted, 404 = already gone
        print(name, "DELETE", url.split("/")[-1], r.status_code)

for name, sw in device_config["switches"].items():       # every switch
    commands = []                                    # the config lines to send
    for v in sw["vlans"]:                            # every VLAN the lab made
        commands.append(f"no vlan {v['id']}")        # e.g. "no vlan 110"
    # SSH in
    conn = ConnectHandler(device_type="cisco_nxos", host=sw["host"], username=user, password=password)
    conn.send_config_set(commands)                   # send the "no vlan" lines
    conn.disconnect()                                # close the SSH session
    print(f"{name:9} removed", commands)             # done
