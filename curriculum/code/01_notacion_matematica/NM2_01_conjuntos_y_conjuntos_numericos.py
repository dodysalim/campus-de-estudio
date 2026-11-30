# Notación Matemática · NM2 · Conjuntos y conjuntos numéricos
#
# EXPLICADO FÁCIL:
# Un conjunto es una canasta; estos símbolos dicen qué hay dentro, cómo se juntan
# canastas y de qué tipo son los números.
#
# FÓRMULAS / SINTAXIS:
#   x ∈ A
#   A ⊆ B
#   A ∪ B
#   A ∩ B
#   {x | x > 0}
#   [a, b]

A = {1, 2, 3, 4}
B = {3, 4, 5}
print("3 ∈ A ->", 3 in A)
print("A ∪ B =", sorted(A | B))
print("A ∩ B =", sorted(A & B))
print("A − B =", sorted(A - B))
print("|A| =", len(A))
print("{3,4} ⊆ A ->", {3, 4} <= A)

# --- RESULTADO ESPERADO ---
# 3 ∈ A -> True
# A ∪ B = [1, 2, 3, 4, 5]
# A ∩ B = [3, 4]
# A − B = [1, 2]
# |A| = 4
# {3,4} ⊆ A -> True
