# Lógica Matemática · LM2 · Inferencias: modus ponens, modus tollens y silogismos
#
# EXPLICADO FÁCIL:
# Si es verdad que «si llueve, hay nubes» y está lloviendo, entonces hay nubes: así
# razonamos.
#
# FÓRMULAS / SINTAXIS:
#   MP: p→q, p ⊢ q
#   MT: p→q, ¬q ⊢ ¬p
#   silogismo hipotético
#   falacias

from itertools import product
def valido(premisas, conclusion):
    return all(conclusion(p, q) for p, q in product([True, False], repeat=2) if all(pr(p, q) for pr in premisas))
imp = lambda a, b: (not a) or b
print("modus ponens:", valido([lambda p, q: imp(p, q), lambda p, q: p], lambda p, q: q))
print("modus tollens:", valido([lambda p, q: imp(p, q), lambda p, q: not q], lambda p, q: not p))
print("afirmar el consecuente (falacia):", valido([lambda p, q: imp(p, q), lambda p, q: q], lambda p, q: p))

# --- RESULTADO ESPERADO ---
# modus ponens: True
# modus tollens: True
# afirmar el consecuente (falacia): False
