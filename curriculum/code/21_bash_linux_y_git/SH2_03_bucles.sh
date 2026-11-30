# Bash, Linux y Git · SH2 · Bucles
#
# EXPLICADO FÁCIL:
# Un bucle repite una orden para cada archivo, cada línea o cada número: renombrar 200
# fotos en un segundo.
#
# FÓRMULAS / SINTAXIS:
#   for x in a b c; do … done
#   for i in {1..5}
#   for f in *.txt
#   while read l; do … done < archivo

for i in {1..3}; do echo "Vuelta $i"; done
touch a.txt b.txt c.txt
for f in *.txt; do mv "$f" "copia_$f"; done
ls
printf "ana\nluis\n" > nombres.txt
while read n; do echo "Hola $n"; done < nombres.txt

# --- RESULTADO ESPERADO ---
# Vuelta 1
# Vuelta 2
# Vuelta 3
# copia_a.txt
# copia_b.txt
# copia_c.txt
# Hola ana
# Hola luis
