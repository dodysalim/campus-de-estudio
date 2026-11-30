# Teoría de Conjuntos · TC1 · Unión e intersección
#
# EXPLICADO FÁCIL:
# Unir dos canastas es juntar todo lo que hay en ambas. Intersectarlas es mirar solo
# lo que tienen en común.
#
# FÓRMULAS / SINTAXIS:
#   A ∪ B (o)
#   A ∩ B (y)
#   disjuntos: A ∩ B = ∅

A = {1, 2, 3, 4}; B = {3, 4, 5, 6}
print("A ∪ B =", sorted(A | B))
print("A ∩ B =", sorted(A & B))
print("¿{1,2} y {7,8} son disjuntos?", {1,2}.isdisjoint({7,8}))

# --- RESULTADO ESPERADO ---
# A ∪ B = [1, 2, 3, 4, 5, 6]
# A ∩ B = [3, 4]
# ¿{1,2} y {7,8} son disjuntos? True
