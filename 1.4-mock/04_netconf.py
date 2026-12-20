"""Step 7: NETCONF with ncclient: read router ospf 104, then change the loopback description."""
import yaml                                       # read device_config.yml
from ncclient import manager                         # the NETCONF client
from autocor.creds import lab_credentials            # DEVICE_USERNAME / DEVICE_PASSWORD

ROUTER = "cat8Kv71"                                  # the router to use (try "cat8Kv72" too)

# A subtree filter: the XML shape of the data we want (only router ospf 104)
OSPF_FILTER = """
<filter>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <router>
      <router-ospf xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ospf">
        <ospf>
          <process-id>
            <id>104</id>
          </process-id>
        </ospf>
      </router-ospf>
    </router>
  </native>
</filter>
"""

# The change: a new description on interface Loopback<num> ({num} is filled in below)
DESCRIPTION_CONFIG = """
<config>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <interface>
      <Loopback>
        <name>{num}</name>
        <description>AUTOCOR-1.4 changed over NETCONF</description>
      </Loopback>
    </interface>
  </native>
</config>
"""

user, password = lab_credentials()                   # username and password
device_config = yaml.safe_load(open("device_config.yml"))    # what we want on the devices
# {"host": "192.168.89.71", "loopback": 140, ...}
router = device_config["routers"][ROUTER]

m = manager.connect(                                 # open the NETCONF session (SSH, port 830)
    host=router["host"],                             # the router's management IP
    port=830,                                        # the NETCONF port
    username=user,                                   # from DEVICE_USERNAME
    password=password,                               # from DEVICE_PASSWORD
    hostkey_verify=False,                            # lab: do not check the SSH host key
    device_params={"name": "iosxe"},                 # tell ncclient it is IOS XE
    timeout=30,                                      # give up after 30 s
)
# read the running config, only the filtered part
reply = m.get_config(source="running", filter=OSPF_FILTER)
print(reply.xml)                                     # the XML answer

config = DESCRIPTION_CONFIG.format(num=router["loopback"])   # put 140 into <name>{num}</name>
# change the running config (merge: the rest stays)
result = m.edit_config(target="running", config=config)
print("edit-config ok:", result.ok)                  # True when the router accepted it
m.close_session()                                    # close the NETCONF session
