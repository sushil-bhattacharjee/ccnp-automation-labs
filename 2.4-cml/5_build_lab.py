# Task 5 (optional): build a two-router lab with the CML Python library (virl2_client), start it, print the testbed
import os                                              # read environment variables
from virl2_client import ClientLibrary                 # pip install virl2-client

client = ClientLibrary(os.environ["CML_URL"],          # logs in for you
                       os.environ["CML_USERNAME"],
                       os.environ["CML_PASSWORD"],
                       ssl_verify=False)               # self-signed certificate

lab = client.create_lab("2.4-ospf-test")               # an empty lab with this title
r1 = lab.create_node("r1", "iosv", -200, 0)            # label, node type, x, y (position on the canvas)
r2 = lab.create_node("r2", "iosv", 200, 0)             # iosv is in every CML edition
r1.configuration = """hostname r1
interface GigabitEthernet0/0
 ip address 10.12.12.1 255.255.255.0
 no shutdown
router ospf 104
 network 10.12.12.0 0.0.0.255 area 0
"""                                                    # day-0 config: used at the first boot
r2.configuration = """hostname r2
interface GigabitEthernet0/0
 ip address 10.12.12.2 255.255.255.0
 no shutdown
router ospf 104
 network 10.12.12.0 0.0.0.255 area 0
"""
lab.connect_two_nodes(r1, r2)                          # a link between their first free interfaces
lab.start()                                            # boot both, wait until they have converged
print(lab.id, lab.state())                             # the new lab ID, STARTED
for n in lab.nodes():                                  # the same as Task 3, through the library
    print(n.label, n.node_definition, n.state)
print(lab.get_pyats_testbed())                         # the same as Task 4
# lab.stop(); lab.wipe(); lab.remove()                 # clean up: stop, erase the disks, delete the lab
