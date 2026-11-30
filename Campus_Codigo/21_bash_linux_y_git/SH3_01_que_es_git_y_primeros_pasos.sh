# Bash, Linux y Git · SH3 · Qué es Git y primeros pasos
#
# EXPLICADO FÁCIL:
# Git es una máquina del tiempo para tu proyecto: guarda fotos (commits) de cada
# momento importante y puedes volver a cualquiera. Es el 'guardar como...' infinito:
# versión1, versión2, versión_final... pero ordenado y sin duplicar archivos.
#
# FÓRMULAS / SINTAXIS:
#   git init
#   git status
#   git add archivo
#   git commit -m "msg"
#   git log
#   git config --global user.name

git init -q
echo "Mi proyecto" > README.md
git add README.md
git commit -q -m "Primer commit"
echo "Se agrega una segunda línea" >> README.md
git status --short
git add README.md
git commit -q -m "Agrega descripción"
git log --format=%s

# --- RESULTADO ESPERADO ---
#  M README.md
# Agrega descripción
# Primer commit
