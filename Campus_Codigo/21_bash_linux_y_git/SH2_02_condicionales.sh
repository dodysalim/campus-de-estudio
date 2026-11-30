# Bash, Linux y Git · SH2 · Condicionales
#
# EXPLICADO FÁCIL:
# Un script también decide: si el archivo existe, lo uso; si no, lo creo. Los
# corchetes [ ] hacen las preguntas.
#
# FÓRMULAS / SINTAXIS:
#   if [ $a -gt 5 ]; then … fi
#   -f archivo
#   [ "$s" = "x" ]
#   $?
#   && ||

edad=20
if [ $edad -ge 18 ]; then
  echo "Mayor de edad"
else
  echo "Menor de edad"
fi
touch datos.txt
if [ -f datos.txt ]; then echo "datos.txt existe"; fi
if [ -d informes ]; then echo "hay informes"; else echo "no hay carpeta informes"; fi
if grep -q "x" datos.txt; then echo "encontrado"; else echo "no hay x"; fi

# --- RESULTADO ESPERADO ---
# Mayor de edad
# datos.txt existe
# no hay carpeta informes
# no hay x
