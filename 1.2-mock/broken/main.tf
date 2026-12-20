terraform {
  required_providers {
    iosxe = {
      source  = "cisco/iosxe"
      version = "~> 1.1"
    }
  }
}

provider "iosxe" {
  devices = [for name, r in var.routers : { name = name, host = r.host }]
}

variable "routers" {
  type = map(object({
    host  = string
    octet = number
  }))
}

resource "iosxe_interface_loopback" "lo122" {
  device            = each.key
  name              = 122
  ip_address        = "10.122.${each.value.octet}.1"
  ipv4_address_mask = "255.255.255.255"
}

resource "iosxe_interface_ospf" "lo122" {
  for_each = var.router

  device      = each.key
  type        = "Loopback"
  name        = "122"
  process_ids = [{ id = 10, areas = [{ area_id = "0" }] }]
}
