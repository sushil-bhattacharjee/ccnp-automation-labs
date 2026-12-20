import xmltodict
import csv
import sys

data = xmltodict.parse(open("vlans.xml").read())["vlans"]["vlan"]
writer = csv.DictWriter(sys.stdout, fieldnames=["id", "name"])
writer.writeheader()
writer.writerows(data)
