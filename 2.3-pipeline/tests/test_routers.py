"""Unit tests (build stage): check the config lines before anything touches a router."""
from routers import ospf_commands, ROUTERS


def test_process_and_router_id():                # the first two lines: the process and its router-id
    cmds = ospf_commands("10.71.72.71")
    assert cmds[0] == "router ospf 104"
    assert cmds[1] == " router-id 10.71.72.71"


def test_interface_in_area_0():                  # Gi4 goes into area 0
    cmds = ospf_commands("10.71.72.71")
    assert "interface GigabitEthernet4" in cmds
    assert " ip ospf 104 area 0" in cmds


def test_router_ids_are_unique():                # two routers with the same router-id never become neighbors
    ids = [r["router_id"] for r in ROUTERS]
    assert len(ids) == len(set(ids))
