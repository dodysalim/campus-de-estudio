# Teoría de Conjuntos · TC1 · Pertenencia, subconjuntos y conjunto vacío
#
# EXPLICADO FÁCIL:
# Si tu canasta tiene manzanas y peras, una manzana pertenece a la canasta. Y las
# manzanas solas forman una canasta más pequeña dentro de la grande: un subconjunto.
#
# FÓRMULAS / SINTAXIS:
#   x ∈ A
#   A ⊆ B
#   ∅ ⊆ A
#   A = B ⇔ A ⊆ B y B ⊆ A
#   |P(A)| = 2ⁿ

from itertools import combinations
A = {1, 2, 3}
subs = [set(c) for r in range(len(A)+1) for c in combinations(sorted(A), r)]
print("subconjuntos de A:", subs)
print("cantidad:", len(subs), "= 2^3 =", 2**3)
print("¿{1,2} ⊆ A?", {1,2} <= A, "  ¿∅ ⊆ A?", set() <= A, "  ¿2 ∈ A?", 2 in A)

# --- RESULTADO ESPERADO ---
# subconjuntos de A: [set(), {1}, {2}, {3}, {1, 2}, {1, 3}, {2, 3}, {1, 2, 3}]
# cantidad: 8 = 2^3 = 8
# ¿{1,2} ⊆ A? True   ¿∅ ⊆ A? True   ¿2 ∈ A? True
