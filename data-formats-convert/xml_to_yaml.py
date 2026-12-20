import xmltodict
import yaml

data = xmltodict.parse(open("vlans.xml").read())["vlans"]["vlan"]
print(yaml.safe_dump(data, sort_keys=False))
