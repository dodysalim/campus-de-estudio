# Teoría de Conjuntos · TC1 · Diferencia, complemento y diferencia simétrica
#
# EXPLICADO FÁCIL:
# La diferencia es lo que tengo yo y tú no. El complemento es todo lo que falta
# respecto al universo.
#
# FÓRMULAS / SINTAXIS:
#   A − B = A ∩ B′
#   A′ = U − A
#   A Δ B = (A∪B) − (A∩B)

U = set(range(1, 11)); A = {1, 2, 3, 4, 5}; B = {4, 5, 6, 7}
print("A − B =", sorted(A - B))
print("complemento de A =", sorted(U - A))
print("A Δ B =", sorted(A ^ B))
print("A − B == A ∩ B′ ?", (A - B) == (A & (U - B)))

# --- RESULTADO ESPERADO ---
# A − B = [1, 2, 3]
# complemento de A = [6, 7, 8, 9, 10]
# A Δ B = [1, 2, 3, 6, 7]
# A − B == A ∩ B′ ? True
