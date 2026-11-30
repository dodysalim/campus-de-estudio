# Estadística · ES2 · Variables aleatorias, esperanza y varianza
#
# EXPLICADO FÁCIL:
# Una variable aleatoria es un número que depende del azar: lo que sale en un dado, el
# tiempo que tarda un cliente. La esperanza es su promedio a largo plazo.
#
# FÓRMULAS / SINTAXIS:
#   E[X] = Σx p(x)
#   Var = E[X²] − E[X]²
#   E[aX+b] = aE[X]+b
#   Var(aX+b) = a²Var(X)

import numpy as np
x = np.array([0,1,2,3]); p = np.array([0.1,0.3,0.4,0.2])
E = (x*p).sum(); V = (x**2*p).sum() - E**2
print("E[X] =", round(E,2), " Var =", round(V,2), " σ =", round(V**.5,3))
print("E[2X+5] =", 2*E+5, " Var(2X+5) =", round(4*V,2))

# --- RESULTADO ESPERADO ---
# E[X] = 1.7  Var = 0.81  σ = 0.9
# E[2X+5] = 8.4  Var(2X+5) = 3.24
