import json
import csv
import sys

data = json.load(open("vlans.json"))
writer = csv.DictWriter(sys.stdout, fieldnames=["id", "name"])
writer.writeheader()
writer.writerows(data)
