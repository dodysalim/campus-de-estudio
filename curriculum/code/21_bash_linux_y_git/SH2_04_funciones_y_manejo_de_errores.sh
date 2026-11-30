# Bash, Linux y Git · SH2 · Funciones y manejo de errores
#
# EXPLICADO FÁCIL:
# Las funciones también existen en Bash: pones un bloque de pasos con nombre y lo
# llamas cuando quieras. Y puedes pedirle al script que se detenga apenas algo falle,
# en lugar de seguir como si nada.
#
# FÓRMULAS / SINTAXIS:
#   f() { … }
#   return n
#   set -euo pipefail
#   trap
#   >&2

saludar() {
  echo "Hola, $1"
}
cuadrado() {
  echo $(( $1 * $1 ))
}
saludar "Ana"
resultado=$(cuadrado 7)
echo "7 al cuadrado = $resultado"
verificar() {
  if [ $# -lt 1 ]; then echo "Falta argumento" >&2; return 1; fi
  echo "ok: $1"
}
verificar datos.csv
verificar || echo "código de salida: $?"

# --- RESULTADO ESPERADO ---
# Hola, Ana
# 7 al cuadrado = 49
# ok: datos.csv
# código de salida: 1
