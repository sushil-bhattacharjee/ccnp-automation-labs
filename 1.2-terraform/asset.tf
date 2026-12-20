# Asset management: identify each router in SNMP (chassis-id, location, contact).
# delete_mode = "attributes" means destroy removes only these three settings,
# not the rest of the SNMP configuration.
resource "iosxe_snmp_server" "asset" {
  for_each = var.routers

  device      = each.key
  chassis_id  = each.key
  location    = each.value.site
  contact     = var.asset_contact
  delete_mode = "attributes"
}
