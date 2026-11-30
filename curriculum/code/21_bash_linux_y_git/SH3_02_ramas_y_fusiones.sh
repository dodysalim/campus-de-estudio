# Bash, Linux y Git · SH3 · Ramas y fusiones
#
# EXPLICADO FÁCIL:
# Una rama es una línea del tiempo paralela: puedes probar una idea nueva sin dañar la
# versión que funciona, y si sale bien, la unes. Es como escribir un borrador aparte
# antes de pasarlo al documento final.
#
# FÓRMULAS / SINTAXIS:
#   git switch -c rama
#   git branch
#   git merge rama
#   git branch -d rama
#   conflictos

git init -q
echo "version 1" > app.txt
git add . && git commit -q -m "Versión inicial"
git switch -q -c nueva-funcion
echo "funcion nueva" >> app.txt
git commit -q -am "Agrega función nueva"
git switch -q main
git merge -q nueva-funcion
cat app.txt
git log --format=%s
git branch

# --- RESULTADO ESPERADO ---
# version 1
# funcion nueva
# Agrega función nueva
# Versión inicial
# * main
#   nueva-funcion
