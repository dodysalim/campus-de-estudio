# Bash, Linux y Git · SH1 · Ver y buscar en archivos
#
# EXPLICADO FÁCIL:
# No tienes que abrir un archivo para mirarlo: con unos comandos lees las primeras
# líneas, cuentas palabras o buscas una palabra como con Ctrl+F, pero en miles de
# archivos a la vez.
#
# FÓRMULAS / SINTAXIS:
#   cat
#   head -n 3
#   tail -n 3
#   wc -l
#   grep -in "texto" archivo
#   find . -name "*.txt"

printf "ana,quito,28\nluis,guayaquil,35\nmaria,quito,41\n" > clientes.csv
cat clientes.csv
head -n 2 clientes.csv
wc -l clientes.csv
grep "quito" clientes.csv
grep -c "quito" clientes.csv

# --- RESULTADO ESPERADO ---
# ana,quito,28
# luis,guayaquil,35
# maria,quito,41
# ana,quito,28
# luis,guayaquil,35
# 3 clientes.csv
# ana,quito,28
# maria,quito,41
# 2
