"""Step 3: read each router's hostname, version and serial number, and save them in assets.csv."""
import os                                        # read the environment variables
import csv                                       # write CSV files
from netmiko import ConnectHandler               # SSH to network devices

routers = [os.environ["CAT8KV71"], os.environ["CAT8KV72"]]   # the routers' IPs (set by the lab)
rows = [["hostname", "ip", "version", "serial"]]             # the CSV: first line = column names

for ip in routers:                               # one router at a time
    device = {                                   # what Netmiko needs to log in
        "device_type": "cisco_xe",
        "host": ip,
        "username": os.environ["DEVICE_USERNAME"],
        "password": os.environ["DEVICE_PASSWORD"],
    }
    conn = ConnectHandler(**device)              # log in over SSH
    output = conn.send_command("show version", use_textfsm=True)   # a list with one dict
    conn.disconnect()                            # log out

    info = output[0]                             # take the dict out of the list
    hostname = info["hostname"]                  # e.g. cat8Kv71
    version = info["version"]                    # e.g. 17.6.5
    serial = info["serial"][0]                   # serial is a list: take the first
    rows.append([hostname, ip, version, serial]) # one more CSV line
    print(hostname, ip, version, serial)         # show progress

f = open("assets.csv", "w", newline="")          # create the CSV file
writer = csv.writer(f)                           # a writer object: lists -> CSV lines
writer.writerows(rows)                           # write every line
f.close()                                        # save and close
print("wrote assets.csv")
