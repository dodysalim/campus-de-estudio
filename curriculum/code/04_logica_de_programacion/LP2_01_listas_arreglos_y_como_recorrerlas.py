# Lógica de Programación · LP2 · Listas (arreglos) y cómo recorrerlas
#
# EXPLICADO FÁCIL:
# Una lista es una fila de casilleros numerados. Para saber qué hay en cada uno, los
# recorres uno por uno.
#
# FÓRMULAS / SINTAXIS:
#   a[0]
#   len(a)
#   recorrer
#   filtrar
#   matriz a[i][j]

notas = [14, 8, 17, 12, 19]
print("promedio:", sum(notas) / len(notas))
print("aprobados (≥ 14):", [n for n in notas if n >= 14])
print("posición del máximo:", notas.index(max(notas)))
matriz = [[1, 2], [3, 4]]
print("matriz[1][0] =", matriz[1][0])

# --- RESULTADO ESPERADO ---
# promedio: 14.0
# aprobados (≥ 14): [14, 17, 19]
# posición del máximo: 4
# matriz[1][0] = 3
