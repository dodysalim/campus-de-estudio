# Lógica Matemática · LM1 · Conectivos: negación, conjunción y disyunción
#
# EXPLICADO FÁCIL:
# «No» invierte, «y» exige las dos cosas, «o» basta con una. Así hablas todos los
# días.
#
# FÓRMULAS / SINTAXIS:
#   ¬p
#   p ∧ q
#   p ∨ q
#   p ⊕ q
#   precedencia ¬ > ∧ > ∨

from itertools import product
print("p q | ¬p  p∧q  p∨q  p⊕q")
for p, q in product([True, False], repeat=2):
    f = lambda b: "V" if b else "F"
    print(f"{f(p)} {f(q)} |  {f(not p)}    {f(p and q)}    {f(p or q)}    {f(p != q)}")

# --- RESULTADO ESPERADO ---
# p q | ¬p  p∧q  p∨q  p⊕q
# V V |  F    V    V    F
# V F |  F    F    V    V
# F V |  V    F    V    V
# F F |  V    F    F    F
