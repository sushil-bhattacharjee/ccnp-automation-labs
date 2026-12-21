# Jinja2 + YAML: show the CLI for every router, without touching a router
import yaml
from jinja2 import Template

# 1. The values: from routers.yaml (a list, one dictionary per router)
routers = yaml.safe_load(open("routers.yaml"))["routers"]

# 2. The template: from vrf_ospf.j2
template = Template(open("vrf_ospf.j2").read())

# 3. Fill in the blanks, router by router
for router in routers:
    config = template.render(router)
    print("!===== " + router["mgmt_ip"] + " =====")
    print(config)
