# Bash, Linux y Git · SH1 · Tuberías y redirecciones
#
# EXPLICADO FÁCIL:
# Una tubería conecta comandos como una línea de ensamblaje: la salida de uno entra al
# siguiente. Cada comando hace una cosa y juntos hacen magia.
#
# FÓRMULAS / SINTAXIS:
#   cmd1 | cmd2
#   > archivo
#   >> archivo
#   < archivo
#   2> errores
#   sort | uniq -c

printf "quito\nguayaquil\nquito\ncuenca\nquito\nguayaquil\n" > ciudades.txt
sort ciudades.txt | uniq -c | sort -nr
printf "ana,28\nluis,35\n" | cut -d, -f1
echo "primera" > salida.txt
echo "segunda" >> salida.txt
cat salida.txt

# --- RESULTADO ESPERADO ---
#       3 quito
#       2 guayaquil
#       1 cuenca
# ana
# luis
# primera
# segunda
