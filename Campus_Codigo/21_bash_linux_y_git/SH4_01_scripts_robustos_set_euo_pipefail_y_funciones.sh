# Bash, Linux y Git · SH4 · Scripts robustos: set -euo pipefail y funciones
#
# EXPLICADO FÁCIL:
# Un script frágil sigue adelante aunque algo falle, y puede borrar lo que no debe. Un
# script robusto se detiene al primer error y avisa claramente.
#
# FÓRMULAS / SINTAXIS:
#   set -euo pipefail
#   "$var"
#   trap
#   local
#   getopts
#   mktemp
#   [[ ]]
#   ShellCheck

#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
saludar() {
  local nombre="${1:-mundo}"
  echo "Hola, $nombre"
}
saludar
saludar "Ana"
echo "carpeta temporal existe: $([[ -d $tmp ]] && echo sí || echo no)"

# --- RESULTADO ESPERADO ---
# Hola, mundo
# Hola, Ana
# carpeta temporal existe: sí
