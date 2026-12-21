# 1.8 NETCONF with ncclient

The scripts of the study page **1.8 NETCONF with ncclient**. Each one does **show, config, show again, save**
(running-config to startup-config), with XML that follows the device's YANG model, over SSH port 830.

| What | Script | Device |
|---|---|---|
| Loopback150, 10.150.71.1/32 | `nc1_loopback.py` | cat8Kv71 |
| GigabitEthernet4, 10.71.72.71/24 | `nc2_gi_ip.py` | cat8Kv71 |
| OSPF 150 (needs Loopback150) | `nc3_ospf.py` | cat8Kv71 |
| VLAN 150 PY_WEB | `nc4_nxos_vlan.py` | nx9K73 |

To remove it all afterwards, run `nm9_cleanup.py` in `1.7-netmiko`.
On the lab workstation `DEVICE_USERNAME` and `DEVICE_PASSWORD` are already set. Run a script with:

```bash
python3 nc1_loopback.py
```

hiTech007 · Sushil · CCIE Automation #70501
