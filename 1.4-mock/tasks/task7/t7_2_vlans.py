"""Task 7-2: remove VLANs 110 and 120 from nx9K73."""
import os                                        # read the environment variables
from netmiko import ConnectHandler               # SSH to network devices

device = {                                       # what Netmiko needs to log in
    "device_type": "cisco_nxos",                 # the platform: NX-OS
    "host": os.environ["NX9K73"],                # nx9K73's IP
    "username": os.environ["DEVICE_USERNAME"],   # the username
    "password": os.environ["DEVICE_PASSWORD"],   # the password
}

conn = ConnectHandler(**device)                  # log in over SSH
conn.send_config_set(["no vlan 110", "no vlan 120"])   # remove both VLANs
print(conn.send_command("show vlan brief"))      # 110 and 120 are gone
conn.disconnect()                                # log out
