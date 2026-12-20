"""Task 4 (optional): 4-1, 4-2 and 4-3 for both routers in one script: one CSV with a line per router."""
import os                                        # read the environment variables
import csv                                       # write CSV files
from netmiko import ConnectHandler               # SSH to network devices

routers = [os.environ["CAT8KV71"], os.environ["CAT8KV72"]]   # the routers' IPs
f = open("assets.csv", "w", newline="")          # one CSV file for both
writer = csv.writer(f)                           # lists -> CSV lines
writer.writerow(["hostname", "ip", "version", "serial"])   # the column names

for ip in routers:                               # one router at a time
    conn = ConnectHandler(device_type="cisco_xe", host=ip,
                          username=os.environ["DEVICE_USERNAME"], password=os.environ["DEVICE_PASSWORD"])
    info = conn.send_command("show version", use_textfsm=True)[0]   # 4-2: parsed, first dict
    conn.disconnect()                            # log out
    writer.writerow([info["hostname"], ip, info["version"], info["serial"][0]])   # 4-3: one line
    print(info["hostname"], ip, info["version"])

f.close()                                        # save and close
print("wrote assets.csv")
