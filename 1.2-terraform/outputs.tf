output "asset_register" {
  description = "What Terraform manages, per router"
  value = {
    for name, r in var.routers : name => {
      mgmt_ip  = r.host
      site     = r.site
      loopback = "${local.lo120_ip[name]}/32"
      acl_in   = iosxe_access_list_extended.tf_in[name].name
    }
  }
}
