# Lógica de Programación · LP2 · Prueba de escritorio y depuración
#
# EXPLICADO FÁCIL:
# Cuando algo no sale bien, no adivines: sigue el programa paso a paso con un lápiz y
# mira cómo cambian las variables.
#
# FÓRMULAS / SINTAXIS:
#   sintaxis
#   ejecución
#   lógica
#   punto de ruptura
#   casos de prueba

def suma_hasta(n):
    total = 0
    for i in range(1, n + 1):
        total += i
        print(f"  i={i}  total={total}")      # traza (prueba de escritorio)
    return total
print("resultado:", suma_hasta(4))
print("caso límite n = 0 →", suma_hasta(0))

# --- RESULTADO ESPERADO ---
#   i=1  total=1
#   i=2  total=3
#   i=3  total=6
#   i=4  total=10
# resultado: 10
# caso límite n = 0 → 0
