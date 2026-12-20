import yaml
import json

data = yaml.safe_load(open("vlans.yaml"))
print(json.dumps(data, indent=2))
