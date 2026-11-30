# Bash, Linux y Git · SH1 · Moverte y manejar archivos
#
# EXPLICADO FÁCIL:
# El sistema de archivos es un árbol de carpetas, como el de tu casa: cuarto dentro de
# piso dentro de edificio. Con pwd ves dónde estás, con cd te mueves y con ls miras
# qué hay.
#
# FÓRMULAS / SINTAXIS:
#   pwd
#   ls -la
#   cd carpeta
#   cd ..
#   mkdir
#   touch
#   cp origen destino
#   mv
#   rm -r

mkdir proyecto
cd proyecto
touch notas.txt datos.csv
mkdir informes
cp notas.txt informes/copia.txt
mv datos.csv ventas.csv
ls
ls informes
rm notas.txt
ls

# --- RESULTADO ESPERADO ---
# informes
# notas.txt
# ventas.csv
# copia.txt
# informes
# ventas.csv
