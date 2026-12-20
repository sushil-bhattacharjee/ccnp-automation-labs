# Interface settings: Loopback120 on every router
resource "iosxe_interface_loopback" "lo120" {
  for_each = var.routers

  device            = each.key
  name              = 120
  description       = "AUTOCOR-1.2 managed by Terraform"
  shutdown          = false
  ipv4_address      = local.lo120_ip[each.key]
  ipv4_address_mask = "255.255.255.255"

  # ACL attachment (inbound). Referencing the ACL makes Terraform create it first.
  ip_access_group_in_enable = true
  ip_access_group_in        = iosxe_access_list_extended.tf_in[each.key].name
}
