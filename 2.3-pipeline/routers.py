"""The two routers and the OSPF settings: one place, used by every stage."""
import os                                        # read the environment variables (set as GitLab CI/CD variables)

ROUTERS = [                                      # one dict per router
    {"name": "cat8Kv71", "host": os.environ.get("CAT8KV71", "192.168.89.71"), "router_id": "10.71.72.71"},
    {"name": "cat8Kv72", "host": os.environ.get("CAT8KV72", "192.168.89.72"), "router_id": "10.71.72.72"},
]
PROCESS_ID = 104                                 # router ospf 104
INTERFACE = "GigabitEthernet4"                   # the link between the routers
AREA = 0                                         # area 0


def device(router):                              # what Netmiko needs to log in to one router
    return {
        "device_type": "cisco_xe",
        "host": router["host"],
        "username": os.environ["DEVICE_USERNAME"],   # masked CI/CD variable
        "password": os.environ["DEVICE_PASSWORD"],   # masked CI/CD variable
    }


def ospf_commands(router_id):                    # the config lines for one router (tested in tests/)
    return [
        f"router ospf {PROCESS_ID}",
        f" router-id {router_id}",
        f"interface {INTERFACE}",
        f" ip ospf {PROCESS_ID} area {AREA}",
    ]
