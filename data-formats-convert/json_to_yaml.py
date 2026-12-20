import json
import yaml

data = json.load(open("vlans.json"))
print(yaml.safe_dump(data, sort_keys=False))
