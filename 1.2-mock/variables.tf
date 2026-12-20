variable "routers" {
  description = "Routers in scope for the mock"
  type = map(object({
    host  = string
    octet = number
  }))
}

variable "mgmt_hosts" {
  description = "Hosts allowed to reach HTTPS on Loopback121"
  type        = list(string)
}
