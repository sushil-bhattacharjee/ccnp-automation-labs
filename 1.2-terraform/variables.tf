variable "routers" {
  description = "IOS XE routers managed by this lab (the small source of truth)"
  type = map(object({
    host  = string # management IP
    octet = number # used to build per-router addresses
    site  = string # asset location written to SNMP
  }))
}

variable "asset_contact" {
  description = "Contact string written to every router (asset management)"
  type        = string
  default     = "AUTOCOR lab - netops"
}
