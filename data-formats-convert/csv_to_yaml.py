import csv
import yaml

data = list(csv.DictReader(open("vlans.csv")))
print(yaml.safe_dump(data, sort_keys=False))
