import csv
import xmltodict

data = list(csv.DictReader(open("vlans.csv")))
print(xmltodict.unparse({"vlans": {"vlan": data}}, pretty=True, indent="  "))
