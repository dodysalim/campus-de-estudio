# Bash, Linux y Git · SH1 · Permisos y procesos
#
# EXPLICADO FÁCIL:
# Cada archivo dice quién puede leerlo, escribirlo o ejecutarlo, como la llave de cada
# habitación. Y la computadora ejecuta muchos procesos a la vez, que puedes ver y
# detener.
#
# FÓRMULAS / SINTAXIS:
#   rwx = 4+2+1
#   chmod 755
#   chmod +x
#   sudo
#   ps aux
#   kill PID
#   export VAR=valor

touch script.sh
chmod 755 script.sh
ls -l script.sh | cut -c1-10
chmod 600 script.sh
ls -l script.sh | cut -c1-10
export SALUDO="Hola"
echo "$SALUDO desde una variable de entorno"

# --- RESULTADO ESPERADO ---
# -rwxr-xr-x
# -rw-------
# Hola desde una variable de entorno
