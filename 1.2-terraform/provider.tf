# One provider, many devices. Credentials come from the environment:
#   IOSXE_USERNAME and IOSXE_PASSWORD
provider "iosxe" {
  devices = [
    for name, r in var.routers : {
      name = name
      host = r.host
    }
  ]
}

locals {
  lo120_ip = { for name, r in var.routers : name => "10.120.${r.octet}.1" }
}
