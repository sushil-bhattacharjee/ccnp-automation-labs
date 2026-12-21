# 1.4 CLI with Netmiko and NETCONF with ncclient

The scripts of the study pages **1.4.5 CLI automation with Netmiko** and **1.4.6 NETCONF with ncclient**.
Each script does the same four steps: **show, config, show again, save** (running-config to startup-config).

| What | Netmiko (CLI over SSH) | NETCONF (XML over SSH, port 830) | Device |
|---|---|---|---|
| Loopback150, 10.150.71.1/32 | `nm1_loopback.py` | `nc1_loopback.py` | cat8Kv71 |
| GigabitEthernet4, 10.71.72.71/24 | `nm2_gi_ip.py` | `nc2_gi_ip.py` | cat8Kv71 |
| OSPF 150 (needs Loopback150) | `nm3_ospf.py` | `nc3_ospf.py` | cat8Kv71 |
| VLAN 150 PY_WEB | `nm4_nxos_vlan.py` | `nc4_nxos_vlan.py` | nx9K73 |
| Remove it all | `nm9_cleanup.py` | | both |

On the lab workstation `DEVICE_USERNAME` and `DEVICE_PASSWORD` are already set. Run a script with:

```bash
python3 nm1_loopback.py
```

Packages: `pip install netmiko ncclient` (already in the workstation's course venv).

hiTech007 · Sushil · CCIE Automation #70501
