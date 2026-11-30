# Notación Matemática · NM2 · Funciones, valor absoluto y partes enteras
#
# EXPLICADO FÁCIL:
# Una función es una máquina: metes un número, hace siempre lo mismo y te devuelve
# otro. Los símbolos describen la máquina.
#
# FÓRMULAS / SINTAXIS:
#   f: A → B
#   f(x) = x²
#   (f ∘ g)(x) = f(g(x))
#   f⁻¹
#   ⌊x⌋
#   ⌈x⌉

import math
f = lambda x: x**2 + 1
g = lambda x: 2*x
print("f(3) =", f(3))
print("(f∘g)(3) = f(g(3)) =", f(g(3)))
print("|-7| =", abs(-7))
print("⌊3.7⌋ =", math.floor(3.7), "  ⌈3.2⌉ =", math.ceil(3.2))
print("máx(2,9,4) =", max(2, 9, 4))

# --- RESULTADO ESPERADO ---
# f(3) = 10
# (f∘g)(3) = f(g(3)) = 37
# |-7| = 7
# ⌊3.7⌋ = 3   ⌈3.2⌉ = 4
# máx(2,9,4) = 9
