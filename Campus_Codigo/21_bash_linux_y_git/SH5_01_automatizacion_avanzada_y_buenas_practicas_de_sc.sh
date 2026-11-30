# Bash, Linux y Git · SH5 · Automatización avanzada y buenas prácticas de scripting
#
# EXPLICADO FÁCIL:
# Un senior convierte tareas repetidas en herramientas confiables: con parámetros,
# ayuda, registros y pruebas.
#
# FÓRMULAS / SINTAXIS:
#   main()
#   --help
#   stderr
#   idempotencia
#   flock
#   xargs -P
#   bats
#   shfmt

#!/usr/bin/env bash
set -euo pipefail
log() { echo "[$(date +%H:%M:%S)] $*" >&2; }
reintentar() {
  local n=0 max=3
  until "$@"; do
    n=$((n+1)); [[ $n -ge $max ]] && return 1
    echo "reintento $n"
  done
}
intentos=0
falla_dos_veces() { intentos=$((intentos+1)); [[ $intentos -ge 3 ]]; }
reintentar falla_dos_veces && echo "exitoso tras $intentos intentos"

# --- RESULTADO ESPERADO ---
# reintento 1
# reintento 2
# exitoso tras 3 intentos
