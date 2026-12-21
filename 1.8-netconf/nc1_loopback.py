# NETCONF: Loopback150 on cat8Kv71 (show, config, save)
import os
from ncclient import manager
from ncclient.xml_ import to_ele

# 1. Open a NETCONF session to cat8Kv71 (SSH, port 830)
device = manager.connect(
    host="192.168.89.71",
    port=830,
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
    hostkey_verify=False,
    allow_agent=False,
    look_for_keys=False,
    device_params={"name": "iosxe"},
)

# 2. Show: ask for interface Loopback150 only (a subtree filter)
show = """
<filter type="subtree">
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <interface>
      <Loopback>
        <name>150</name>
      </Loopback>
    </interface>
  </native>
</filter>
"""
output = device.get_config(source="running", filter=show)
print(output)

# 3. Config: the same settings as XML (merged into the running config)
config = """
<config>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <interface>
      <Loopback>
        <name>150</name>
        <description>made by NETCONF</description>
        <ip>
          <address>
            <primary>
              <address>10.150.71.1</address>
              <mask>255.255.255.255</mask>
            </primary>
          </address>
        </ip>
      </Loopback>
    </interface>
  </native>
</config>
"""
reply = device.edit_config(target="running", config=config)
print("config ok:", reply.ok)

# 4. Show again: check the change
output = device.get_config(source="running", filter=show)
print(output)

# 5. Save: running-config to startup-config (the cisco-ia save-config RPC)
save = '<save-config xmlns="http://cisco.com/yang/cisco-ia"/>'
output = device.dispatch(to_ele(save))
print(output)

# 6. Close the session
device.close_session()
