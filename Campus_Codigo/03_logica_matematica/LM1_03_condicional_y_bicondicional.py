# Lógica Matemática · LM1 · Condicional y bicondicional
#
# EXPLICADO FÁCIL:
# «Si llueve, me mojo». Solo es mentira si llueve y no me mojo. Si no llueve, la
# promesa no se rompe.
#
# FÓRMULAS / SINTAXIS:
#   p → q ≡ ¬p ∨ q
#   contrarrecíproco ¬q → ¬p
#   p ↔ q

from itertools import product
f = lambda b: "V" if b else "F"
print("p q | p→q  q→p  p↔q  ¬q→¬p")
for p, q in product([True, False], repeat=2):
    imp = (not p) or q
    print(f"{f(p)} {f(q)} |  {f(imp)}    {f((not q) or p)}    {f(p == q)}     {f(q or (not p))}")

# --- RESULTADO ESPERADO ---
# p q | p→q  q→p  p↔q  ¬q→¬p
# V V |  V    V    V     V
# V F |  F    V    F     F
# F V |  V    F    F     V
# F F |  V    V    V     V
