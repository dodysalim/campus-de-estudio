# Bash, Linux y Git · SH4 · grep, sed y awk: el trío del texto
#
# EXPLICADO FÁCIL:
# Estas tres herramientas son como tijeras, corrector y calculadora para archivos de
# texto: grep busca, sed reemplaza, awk calcula por columnas.
#
# FÓRMULAS / SINTAXIS:
#   grep -E
#   sed s///g
#   awk -F
#   NR / NF
#   sort | uniq -c
#   cut
#   tr
#   xargs
#   jq

cat > ventas.csv <<EOF
ciudad,producto,total
Quito,Mouse,15
Guayaquil,Laptop,800
Quito,Laptop,800
Cuenca,Silla,60
EOF
awk -F, 'NR>1 {t[$1]+=$3} END {for (c in t) print c, t[c]}' ventas.csv | sort
grep -c Laptop ventas.csv
sed -n '2,3p' ventas.csv
cut -d, -f2 ventas.csv | tail -n +2 | sort | uniq -c | sort -rn | head -2

# --- RESULTADO ESPERADO ---
# Cuenca 60
# Guayaquil 800
# Quito 815
# 2
# Quito,Mouse,15
# Guayaquil,Laptop,800
#       2 Laptop
#       1 Silla
