# Lógica Matemática · LM1 · Tablas de verdad, tautologías y contradicciones
#
# EXPLICADO FÁCIL:
# Una tabla de verdad prueba todos los casos posibles para ver cuándo una frase
# compuesta es verdadera.
#
# FÓRMULAS / SINTAXIS:
#   2ⁿ filas
#   tautología
#   contradicción
#   contingencia
#   A ≡ B

from itertools import product
def clasifica(f, n=2):
    r = [f(*v) for v in product([True, False], repeat=n)]
    return "tautología" if all(r) else "contradicción" if not any(r) else "contingencia"
print("p ∨ ¬p:", clasifica(lambda p, q: p or not p))
print("p ∧ ¬p:", clasifica(lambda p, q: p and not p))
print("(p → q) ∨ (q → p):", clasifica(lambda p, q: ((not p) or q) or ((not q) or p)))
print("p ∧ q:", clasifica(lambda p, q: p and q))

# --- RESULTADO ESPERADO ---
# p ∨ ¬p: tautología
# p ∧ ¬p: contradicción
# (p → q) ∨ (q → p): tautología
# p ∧ q: contingencia
