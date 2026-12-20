# OSPF: process 10 (baseline OSPF 1 is not touched)
resource "iosxe_ospf" "p10" {
  for_each = var.routers

  device                = each.key
  process_id            = 10
  router_id             = local.lo120_ip[each.key]
  log_adjacency_changes = true
}

# Interface-level OSPF: "ip ospf 10 area 0" and cost on Loopback120
resource "iosxe_interface_ospf" "lo120" {
  for_each = var.routers

  device = each.key
  type   = "Loopback"
  name   = "120"
  cost   = 10
  process_ids = [
    {
      id = 10
      areas = [
        {
          area_id = "0"
        }
      ]
    }
  ]

  depends_on = [iosxe_interface_loopback.lo120, iosxe_ospf.p10]
}
