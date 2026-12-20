import csv
import json

data = list(csv.DictReader(open("vlans.csv")))
print(json.dumps(data, indent=2))
