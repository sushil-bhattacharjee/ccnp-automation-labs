"""Stage 4 (post-validation): show ip ospf neighbor (must be FULL) and show running-config, into reports/postvalidation.md."""
import os                                        # make the reports folder
import sys                                       # exit code: 1 = fail the job
import time                                      # wait for OSPF
from netmiko import ConnectHandler               # SSH to the routers
from routers import ROUTERS, PROCESS_ID, INTERFACE, device

os.makedirs("reports", exist_ok=True)
time.sleep(40)                                   # give OSPF time to form the neighbor
lines = ["# Post-validation", ""]
ok = True

for r in ROUTERS:                                # each router
    conn = ConnectHandler(**device(r))
    nbr = conn.send_command(f"show ip ospf neighbor {INTERFACE}")
    run = conn.send_command(f"show running-config | section router ospf {PROCESS_ID}")
    intf = conn.send_command(f"show running-config interface {INTERFACE}")
    conn.disconnect()

    full = "FULL" in nbr                         # the neighbor must be FULL
    ok = ok and full
    lines += [f"## {r['name']}: neighbor {'FULL' if full else 'NOT FULL'}", "",
              "```", nbr.strip(), "```", "", "```", run.strip(), "", intf.strip(), "```", ""]
    print(r["name"], "neighbor FULL:", full)

open("reports/postvalidation.md", "w").write("\n".join(lines))
print("wrote reports/postvalidation.md")
sys.exit(0 if ok else 1)                         # no FULL neighbor: the pipeline shows red
