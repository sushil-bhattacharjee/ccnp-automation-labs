import json
import xmltodict

data = json.load(open("vlans.json"))
print(xmltodict.unparse({"vlans": {"vlan": data}}, pretty=True, indent="  "))
