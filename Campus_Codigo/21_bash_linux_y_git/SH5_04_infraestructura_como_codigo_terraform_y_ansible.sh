# Bash, Linux y Git · SH5 · Infraestructura como código: Terraform y Ansible
#
# EXPLICADO FÁCIL:
# En vez de hacer clic en consolas para crear servidores, escribes un archivo que
# describe lo que quieres y la herramienta lo construye siempre igual.
#
# FÓRMULAS / SINTAXIS:
#   Terraform
#   init / plan / apply
#   state
#   módulos
#   Ansible
#   playbook
#   drift
#   Vault

resource "aws_s3_bucket" "datos" {
  bucket = "mi-empresa-datos-${var.entorno}"
  tags   = { entorno = var.entorno }
}
variable "entorno" { type = string }
output "bucket" { value = aws_s3_bucket.datos.id }

# Ciclo: terraform init → plan → apply
