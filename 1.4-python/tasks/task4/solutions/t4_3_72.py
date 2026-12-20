"""Task 4-3 (solution): save hostname, version and serial in a CSV file on cat8Kv72."""
import csv                                       # write CSV files
import os                                        # read the environment variables
from netmiko import ConnectHandler               # SSH to network devices

device = {                                       # what Netmiko needs to log in
    "device_type": "cisco_xe",                   # the platform: IOS XE
    "host": os.environ["CAT8KV72"],              # cat8Kv72's IP
    "username": os.environ["DEVICE_USERNAME"],   # the username
    "password": os.environ["DEVICE_PASSWORD"],   # the password
}

conn = ConnectHandler(**device)                  # log in over SSH
output = conn.send_command("show version", use_textfsm=True)   # parsed: a list with one dict
conn.disconnect()                                # log out
info = output[0]                                 # take the dict out of the list

f = open("assets_cat8Kv72.csv", "w", newline="")   # create the CSV file
writer = csv.writer(f)                           # a writer object: lists -> CSV lines
writer.writerow(["hostname", "version", "serial"])   # first line: the column names
writer.writerow([info["hostname"], info["version"], info["serial"][0]])   # second line: the values
f.close()                                        # save and close
print("wrote assets_cat8Kv72.csv")
