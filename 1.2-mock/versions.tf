terraform {
  required_version = ">= 1.6.0"

  required_providers {
    iosxe = {
      source  = "CiscoDevNet/iosxe"
      version = "~> 1.1" # v1.x talks NETCONF (TCP 830); RESTCONF support was removed in 1.0.0
    }
  }
}
