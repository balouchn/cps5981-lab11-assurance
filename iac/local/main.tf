terraform {
  required_providers {
    local = {
      source = "hashicorp/local"
      version = "2.5.2"
    }
  }
}

resource "local_file" "security_group" {
  filename = "${path.module}/rendered/administration.txt"
  content  = "admin_ssh=restricted"
}

