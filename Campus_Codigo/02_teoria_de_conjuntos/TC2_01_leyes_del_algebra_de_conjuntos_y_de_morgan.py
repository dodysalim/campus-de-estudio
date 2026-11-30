# Teoría de Conjuntos · TC2 · Leyes del álgebra de conjuntos y De Morgan
#
# EXPLICADO FÁCIL:
# Igual que en aritmética hay reglas para operar, con conjuntos también: por ejemplo,
# lo que NO es «A o B» es «no A y no B».
#
# FÓRMULAS / SINTAXIS:
#   (A∪B)′ = A′∩B′
#   (A∩B)′ = A′∪B′
#   absorción

U = set(range(1, 11)); A = {1,2,3,4}; B = {3,4,5,6}
print("(A∪B)′ =", sorted(U-(A|B)), "  A′∩B′ =", sorted((U-A)&(U-B)))
print("(A∩B)′ =", sorted(U-(A&B)), "  A′∪B′ =", sorted((U-A)|(U-B)))
print("absorción A ∪ (A ∩ B) == A ?", (A | (A & B)) == A)

# --- RESULTADO ESPERADO ---
# (A∪B)′ = [7, 8, 9, 10]   A′∩B′ = [7, 8, 9, 10]
# (A∩B)′ = [1, 2, 5, 6, 7, 8, 9, 10]   A′∪B′ = [1, 2, 5, 6, 7, 8, 9, 10]
# absorción A ∪ (A ∩ B) == A ? True
