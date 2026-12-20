# ACLs: extended ACL TF-AUTOCOR-IN
resource "iosxe_access_list_extended" "tf_in" {
  for_each = var.routers

  device = each.key
  name   = "TF-AUTOCOR-IN"
  entries = [
    {
      sequence = 10
      remark   = "Allow SSH from the lab management subnet"
    },
    {
      sequence               = 20
      ace_rule_action        = "permit"
      ace_rule_protocol      = "tcp"
      source_prefix          = "192.168.89.0"
      source_prefix_mask     = "0.0.0.255"
      destination_any        = true
      destination_port_equal = "22"
    },
    {
      sequence          = 30
      ace_rule_action   = "permit"
      ace_rule_protocol = "icmp"
      source_any        = true
      destination_any   = true
    },
    {
      sequence          = 40
      ace_rule_action   = "deny"
      ace_rule_protocol = "ip"
      source_any        = true
      destination_any   = true
      log               = true
    },
  ]
}
