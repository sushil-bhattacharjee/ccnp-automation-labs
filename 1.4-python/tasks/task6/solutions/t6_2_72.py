"""Task 6-2 (solution): change the Loopback140 description over NETCONF on cat8Kv72."""
import os                                        # read the environment variables
from ncclient import manager                     # the NETCONF client

m = manager.connect(                             # open a NETCONF session (SSH port 830)
    host=os.environ["CAT8KV72"],                 # cat8Kv72's IP
    port=830,                                    # NETCONF port
    username=os.environ["DEVICE_USERNAME"],      # the username
    password=os.environ["DEVICE_PASSWORD"],      # the password
    hostkey_verify=False,                        # lab: do not check the SSH host key
)

description = """
<config>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <interface>
      <Loopback>
        <name>140</name>
        <description>changed over NETCONF</description>
      </Loopback>
    </interface>
  </native>
</config>
"""                                              # interface Loopback140 / description changed over NETCONF

reply = m.edit_config(target="running", config=description)   # change it (merge: the rest stays)
print("edit-config ok:", reply.ok)               # True = done
m.close_session()                                # close the session
