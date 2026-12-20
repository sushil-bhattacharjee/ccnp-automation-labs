"""Task 6-1 (exercise): read router ospf 104 over NETCONF on cat8Kv72. Fill in every ____ , then run it."""
import os                                        # read the environment variables
from ncclient import manager                     # the NETCONF client

m = manager.connect(                             # open a NETCONF session (SSH port 830)
    host=os.environ["____"],                 # TODO 1: the variable that holds cat8Kv72's IP
    port=____,                                    # TODO 2: the NETCONF port
    username=os.environ["DEVICE_USERNAME"],      # the username
    password=os.environ["DEVICE_PASSWORD"],      # the password
    hostkey_verify=False,                        # lab: do not check the SSH host key
)

ospf_filter = """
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
"""                                              # only router ospf 104

reply = m.get_config(source="____", filter=ospf_filter)   # TODO 3: the datastore
print(reply)                                     # the XML of router ospf 104
m.close_session()                                # close the session
