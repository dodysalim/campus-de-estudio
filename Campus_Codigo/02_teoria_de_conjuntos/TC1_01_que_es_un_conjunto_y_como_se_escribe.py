# Teoría de Conjuntos · TC1 · Qué es un conjunto y cómo se escribe
#
# EXPLICADO FÁCIL:
# Un conjunto es una bolsa de cosas distintas: las frutas de tu canasta, los números
# pares, los alumnos de tu curso. Lo importante es saber qué está dentro y qué no.
#
# FÓRMULAS / SINTAXIS:
#   A = {a, b, c}
#   A = {x | propiedad}
#   ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ
#   U (universal)

A = {1, 2, 3, 3, 2}
print("A =", A, "→ los repetidos no cuentan; tamaño =", len(A))
pares = {x for x in range(1, 11) if x % 2 == 0}
print("pares hasta 10:", sorted(pares))
print("¿{1,2,3} == {3,2,1}?", {1,2,3} == {3,2,1}, "(el orden no importa)")

# --- RESULTADO ESPERADO ---
# A = {1, 2, 3} → los repetidos no cuentan; tamaño = 3
# pares hasta 10: [2, 4, 6, 8, 10]
# ¿{1,2,3} == {3,2,1}? True (el orden no importa)
