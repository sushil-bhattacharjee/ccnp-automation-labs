"""Stage 3 (deploy): send the OSPF config to each router over SSH; every CLI line goes to logs/session_<router>.log."""
import os                                        # make the logs folder
from netmiko import ConnectHandler               # SSH to the routers
from routers import ROUTERS, ospf_commands, device

os.makedirs("logs", exist_ok=True)               # session logs go here (kept as a job artifact)

for r in ROUTERS:                                # each router
    dev = device(r)                              # host, username, password
    dev["session_log"] = f"logs/session_{r['name']}.log"   # Netmiko writes everything sent and received here
    conn = ConnectHandler(**dev)                 # log in over SSH
    output = conn.send_config_set(ospf_commands(r["router_id"]))   # config mode, the lines, exit
    print(output)                                # shown in the job log too
    conn.save_config()                           # write memory
    conn.disconnect()                            # log out
    print(r["name"], "deployed, log:", dev["session_log"])
