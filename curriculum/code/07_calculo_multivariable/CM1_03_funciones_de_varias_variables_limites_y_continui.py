# Cálculo Multivariable · CM1 · Funciones de varias variables, límites y continuidad
#
# EXPLICADO FÁCIL:
# La temperatura de una habitación depende de tres cosas: x, y, z. Una función de
# varias variables asigna un número a cada punto del espacio.
#
# FÓRMULAS / SINTAXIS:
#   curvas de nivel f = c
#   límite por todos los caminos
#   polares: x = r cos θ, y = r sen θ

import numpy as np
f = lambda x,y: x*y/(x**2+y**2)
for m in (0, 1, 2):
    t = 1e-6
    print(f"camino y = {m}x → f ≈ {f(t, m*t):.3f}")
print("distintos caminos dan distinto valor → el límite en (0,0) NO existe")

# --- RESULTADO ESPERADO ---
# camino y = 0x → f ≈ 0.000
# camino y = 1x → f ≈ 0.500
# camino y = 2x → f ≈ 0.400
# distintos caminos dan distinto valor → el límite en (0,0) NO existe
