# Lógica de Programación · LP3 · Complejidad: cuánto tarda un algoritmo (Big-O)
#
# EXPLICADO FÁCIL:
# Si tu amigo busca un nombre en una lista de 10 personas o de 10 millones, ¿tarda lo
# mismo? Big-O mide cómo crece el trabajo cuando crecen los datos.
#
# FÓRMULAS / SINTAXIS:
#   O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)

import math
print(f"{'n':>10} {'log n':>8} {'n log n':>12} {'n²':>16}")
for n in (10, 1000, 1_000_000):
    print(f"{n:>10} {math.log2(n):>8.1f} {n*math.log2(n):>12.0f} {n*n:>16}")

# --- RESULTADO ESPERADO ---
#          n    log n      n log n               n²
#         10      3.3           33              100
#       1000     10.0         9966          1000000
#    1000000     19.9     19931569    1000000000000
