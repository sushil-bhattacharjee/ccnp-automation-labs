# 1.7 CLI with Netmiko

The scripts of the study page **1.7 CLI with Netmiko**. Each one does **show, config, show again, save**
(running-config to startup-config), with the same CLI lines you would type by hand.

| What | Script | Device |
|---|---|---|
| Loopback150, 10.150.71.1/32 | `nm1_loopback.py` | cat8Kv71 |
| GigabitEthernet4, 10.71.72.71/24 | `nm2_gi_ip.py` | cat8Kv71 |
| OSPF 150 (needs Loopback150) | `nm3_ospf.py` | cat8Kv71 |
| VLAN 150 PY_WEB | `nm4_nxos_vlan.py` | nx9K73 |
| OSPF 150 again, Gi5 in area 0 point-to-point, both routers, from a Jinja2 template (`ospf.j2`) | `ospf_j2.py` | cat8Kv71, cat8Kv72 |
| Remove it all (also after 1.8 NETCONF) | `nm9_cleanup.py` | both |

On the lab workstation `DEVICE_USERNAME` and `DEVICE_PASSWORD` are already set. Run a script with:

```bash
python3 nm1_loopback.py
```

hiTech007 · Sushil · CCIE Automation #70501
