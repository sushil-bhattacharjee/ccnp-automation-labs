import yaml
import csv
import sys

data = yaml.safe_load(open("vlans.yaml"))
writer = csv.DictWriter(sys.stdout, fieldnames=["id", "name"])
writer.writeheader()
writer.writerows(data)
