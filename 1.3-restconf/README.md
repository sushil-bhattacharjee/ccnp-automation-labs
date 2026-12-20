# 1.3 RESTCONF guided lab: payloads

Each file is a request body for the Guided Lab steps (curl -d @payloads/<file>).

| File                         | Method and URL (after /restconf/data/)                                              |
|------------------------------|-------------------------------------------------------------------------------------|
| ospf10.json                  | PUT  Cisco-IOS-XE-native:native/router/Cisco-IOS-XE-ospf:router-ospf/ospf/process-id=10 |
| acl.json                     | PUT  Cisco-IOS-XE-native:native/ip/access-list/Cisco-IOS-XE-acl:extended=RC-AUTOCOR-IN |
| loopback130.json             | PUT  Cisco-IOS-XE-native:native/interface/Loopback=130                               |
| loopback130-desc-patch.json  | PATCH Cisco-IOS-XE-native:native/interface/Loopback=130                              |
| acl-two-rules.json           | PUT  the ACL URL above (only sequences 20 and 40)                                   |
| loopback131-ietf.json        | PUT  ietf-interfaces:interfaces/interface=Loopback131                               |
| vlans-cat9k.json             | PATCH Cisco-IOS-XE-native:native/vlan (Catalyst 9000 only, not sent in this lab)    |
