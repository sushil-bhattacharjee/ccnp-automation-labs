# ai_snippet.py: code an AI assistant wrote for "back up the config of a router". Do not use it: find the problems.
import subprocess
import requests
from netmiko import ConnectHandler

host = input("router: ")
subprocess.run(f"ping -c 1 {host}", shell=True)
r = requests.get(f"https://{host}/restconf/data/Cisco-IOS-XE-native:native", auth=("admin", "Cisco123"), verify=False)
dev = ConnectHandler(device_type="cisco_ios", host=host, username="admin", password="Cisco123")
open("backup.txt", "w").write(dev.send_command("show running-config"))
