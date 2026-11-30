# Bash, Linux y Git · SH2 · Variables y entrada de datos
#
# EXPLICADO FÁCIL:
# Un script es una lista de comandos guardada en un archivo para ejecutarla cuando
# quieras: una receta que se cocina sola. Las variables guardan datos como etiquetas
# pegadas en cajas.
#
# FÓRMULAS / SINTAXIS:
#   #!/bin/bash
#   var=valor
#   $var
#   $1 $2 $#
#   read x
#   $(comando)
#   $((a + b))

nombre="Ana"
edad=28
echo "Hola $nombre, tienes $edad años"
siguiente=$((edad + 1))
echo "El próximo año tendrás $siguiente"
fecha_larga=$(echo "2026-10-19" | tr "-" "/")
echo "Fecha: $fecha_larga"
set -- uno dos tres
echo "Primero: $1, total: $#"

# --- RESULTADO ESPERADO ---
# Hola Ana, tienes 28 años
# El próximo año tendrás 29
# Fecha: 2026/10/19
# Primero: uno, total: 3
