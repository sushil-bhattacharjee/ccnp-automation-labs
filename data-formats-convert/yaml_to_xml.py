import yaml
import xmltodict

data = yaml.safe_load(open("vlans.yaml"))
print(xmltodict.unparse({"vlans": {"vlan": data}}, pretty=True, indent="  "))
