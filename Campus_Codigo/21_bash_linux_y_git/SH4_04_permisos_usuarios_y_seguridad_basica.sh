# Bash, Linux y Git · SH4 · Permisos, usuarios y seguridad básica
#
# EXPLICADO FÁCIL:
# Cada archivo tiene dueño, grupo y reglas sobre quién puede leer, escribir o
# ejecutar. Dar permisos de más es dejar la puerta sin llave.
#
# FÓRMULAS / SINTAXIS:
#   chmod 750
#   chown
#   sudo
#   ssh-keygen
#   ~/.ssh
#   ufw
#   fail2ban
#   mínimo privilegio

f=$(mktemp)
chmod 640 "$f"
stat -c "%a %A" "$f"
chmod u+x "$f"
stat -c "%a %A" "$f"
rm -f "$f"

# --- RESULTADO ESPERADO ---
# 640 -rw-r-----
# 740 -rwxr-----
