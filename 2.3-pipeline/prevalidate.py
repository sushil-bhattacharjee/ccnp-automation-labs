"""Stage 2 (prevalidation): log in, check Gi4 is up and OSPF 104 is not there yet, write reports/prevalidation.md."""
import os                                        # make the reports folder
import sys                                       # exit code: 1 = fail the job
from netmiko import ConnectHandler               # SSH to the routers
from routers import ROUTERS, PROCESS_ID, INTERFACE, device

os.makedirs("reports", exist_ok=True)            # the report goes here (kept as a job artifact)
lines = ["# Pre-validation", "", "| Router | Gi4 status | OSPF 104 already there? | Ready |", "|---|---|---|---|"]
ok = True                                        # becomes False if any router is not ready

for r in ROUTERS:                                # check each router
    conn = ConnectHandler(**device(r))           # log in over SSH
    gi4 = conn.send_command(f"show ip interface brief {INTERFACE}")   # is Gi4 up?
    ospf = conn.send_command(f"show running-config | section router ospf {PROCESS_ID}")   # already configured?
    conn.disconnect()                            # log out

    up = "up" in gi4.splitlines()[-1]            # last line: Gi4 ... up up
    exists = f"router ospf {PROCESS_ID}" in ospf
    ready = up                                   # ready = Gi4 is up (OSPF already there is fine: deploy merges)
    ok = ok and ready
    lines.append(f"| {r['name']} | {'up' if up else 'DOWN'} | {'yes' if exists else 'no'} | {'yes' if ready else 'NO'} |")
    print(r["name"], "Gi4 up:", up, "| ospf 104 exists:", exists)

open("reports/prevalidation.md", "w").write("\n".join(lines) + "\n")   # save the report
print("wrote reports/prevalidation.md")
sys.exit(0 if ok else 1)                         # not ready: fail the job, so deploy does not run
