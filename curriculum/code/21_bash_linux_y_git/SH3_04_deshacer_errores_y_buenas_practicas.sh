# Bash, Linux y Git · SH3 · Deshacer errores y buenas prácticas
#
# EXPLICADO FÁCIL:
# Equivocarse es normal y Git lo sabe: puedes ver qué cambió, deshacer un cambio o
# volver a una versión anterior sin perder el resto de la historia.
#
# FÓRMULAS / SINTAXIS:
#   git diff
#   git restore
#   git revert
#   git stash
#   commits pequeños
#   mensajes claros

git init -q
echo "texto original" > nota.txt
git add . && git commit -q -m "Nota inicial"
echo "cambio por error" > nota.txt
git diff --stat | tail -1
git restore nota.txt
cat nota.txt

# --- RESULTADO ESPERADO ---
#  1 file changed, 1 insertion(+), 1 deletion(-)
# texto original
