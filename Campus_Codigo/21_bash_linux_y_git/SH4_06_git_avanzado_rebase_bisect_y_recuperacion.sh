# Bash, Linux y Git · SH4 · Git avanzado: rebase, bisect y recuperación
#
# EXPLICADO FÁCIL:
# Git guarda toda la historia, así que casi nada se pierde. Con rebase ordenas tu
# historia, con bisect encuentras qué cambio rompió algo y con reflog recuperas lo que
# creías borrado.
#
# FÓRMULAS / SINTAXIS:
#   rebase -i
#   cherry-pick
#   stash
#   bisect
#   reflog
#   reset
#   revert
#   worktree
#   hooks

cd "$(mktemp -d)"
git init -q
git config user.email a@b.c; git config user.name Ana
for i in 1 2 3 4; do echo "v$i" > f.txt; git add f.txt; git commit -q -m "cambio $i"; done
git log --format=%s | cat
git reset -q --hard HEAD~2
echo "tras reset:" ; git log --format=%s | cat
echo "reflog conserva lo borrado:"; git reflog --format=%gs | head -3

# --- RESULTADO ESPERADO ---
# cambio 4
# cambio 3
# cambio 2
# cambio 1
# tras reset:
# cambio 2
# cambio 1
# reflog conserva lo borrado:
# reset: moving to HEAD~2
# commit: cambio 4
# commit: cambio 3
