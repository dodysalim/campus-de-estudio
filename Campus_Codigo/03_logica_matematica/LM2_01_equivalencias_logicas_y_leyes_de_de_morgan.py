# Lógica Matemática · LM2 · Equivalencias lógicas y leyes de De Morgan
#
# EXPLICADO FÁCIL:
# Decir «no es cierto que llueva y haga frío» es lo mismo que «no llueve o no hace
# frío».
#
# FÓRMULAS / SINTAXIS:
#   ¬(p∧q) ≡ ¬p∨¬q
#   ¬(p∨q) ≡ ¬p∧¬q
#   p→q ≡ ¬p∨q
#   absorción

from itertools import product
eq = lambda f, g: all(f(p, q) == g(p, q) for p, q in product([True, False], repeat=2))
print("De Morgan 1:", eq(lambda p, q: not (p and q), lambda p, q: (not p) or (not q)))
print("De Morgan 2:", eq(lambda p, q: not (p or q), lambda p, q: (not p) and (not q)))
print("absorción:", eq(lambda p, q: p or (p and q), lambda p, q: p))
print("p→q ≡ ¬p∨q:", eq(lambda p, q: (not p) or q, lambda p, q: (not p) or q))

# --- RESULTADO ESPERADO ---
# De Morgan 1: True
# De Morgan 2: True
# absorción: True
# p→q ≡ ¬p∨q: True
