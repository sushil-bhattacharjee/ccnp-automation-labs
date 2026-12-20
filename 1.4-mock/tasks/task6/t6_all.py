"""Task 6 (optional): 6-1 and 6-2 for both routers in one script."""
import os                                        # read the environment variables
from ncclient import manager                     # the NETCONF client

OSPF = ('<filter><native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native"><router>'
        '<router-ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf"><ospf><process-id><id>104</id>'
        '</process-id></ospf></router-ospf></router></native></filter>')               # 6-1: only router ospf 104
DESC = ('<config><native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native"><interface><Loopback>'
        '<name>140</name><description>changed over NETCONF</description></Loopback></interface></native></config>')   # 6-2

for var in ["CAT8KV71", "CAT8KV72"]:             # each router
    m = manager.connect(host=os.environ[var], port=830, username=os.environ["DEVICE_USERNAME"],
                        password=os.environ["DEVICE_PASSWORD"], hostkey_verify=False)
    print(var, m.get_config(source="running", filter=OSPF))   # 6-1: read
    print(var, "edit-config ok:", m.edit_config(target="running", config=DESC).ok)   # 6-2: change
    m.close_session()                            # close the session
