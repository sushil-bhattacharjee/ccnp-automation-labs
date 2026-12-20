import xmltodict
import json

data = xmltodict.parse(open("vlans.xml").read())["vlans"]["vlan"]
print(json.dumps(data, indent=2))
