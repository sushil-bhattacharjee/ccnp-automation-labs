# NETCONF: VLAN 150 on nx9K73 (show, config, save)
import os
from ncclient import manager
from ncclient.xml_ import to_ele

# 1. Open a NETCONF session to nx9K73 (SSH, port 830)
device = manager.connect(
    host="192.168.89.73",
    port=830,
    username=os.environ["DEVICE_USERNAME"],
    password=os.environ["DEVICE_PASSWORD"],
    hostkey_verify=False,
    allow_agent=False,
    look_for_keys=False,
)

# 2. Show: ask for VLAN 150 only (a subtree filter)
show = """
<filter type="subtree">
  <System xmlns="http://cisco.com/ns/yang/cisco-nx-os-device">
    <bd-items>
      <bd-items>
        <BD-list>
          <fabEncap>vlan-150</fabEncap>
        </BD-list>
      </bd-items>
    </bd-items>
  </System>
</filter>
"""
output = device.get_config(source="running", filter=show)
print(output)

# 3. Config: the same settings as XML (merged into the running config)
#    A VLAN name has no spaces: use PY_WEB, not "PY WEB" (the switch answers "invalid vlan name")
config = """
<config>
  <System xmlns="http://cisco.com/ns/yang/cisco-nx-os-device">
    <bd-items>
      <bd-items>
        <BD-list>
          <fabEncap>vlan-150</fabEncap>
          <name>PY_WEB</name>
        </BD-list>
      </bd-items>
    </bd-items>
  </System>
</config>
"""
reply = device.edit_config(target="running", config=config)
print("config ok:", reply.ok)

# 4. Show again: check the change
output = device.get_config(source="running", filter=show)
print(output)

# 5. Save: copy running-config startup-config (an NX-OS RPC)
save = """
<copy_running_config_src xmlns="http://cisco.com/ns/yang/cisco-nx-os-device">
  <startup-config/>
</copy_running_config_src>
"""
output = device.dispatch(to_ele(save))
print(output)

# 6. Close the session
device.close_session()
