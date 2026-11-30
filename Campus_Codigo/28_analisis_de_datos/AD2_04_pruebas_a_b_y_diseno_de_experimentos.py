# Análisis de Datos · AD2 · Pruebas A/B y diseño de experimentos
#
# EXPLICADO FÁCIL:
# Para saber si un botón verde vende más que el azul, muestras cada versión a mitad de
# los visitantes al azar y comparas.
#
# FÓRMULAS / SINTAXIS:
#   aleatorización
#   MDE
#   tamaño de muestra
#   prueba de proporciones
#   peeking
#   Bonferroni

import numpy as np
from scipy import stats
A = (200, 4000)   # conversiones, visitantes
B = (260, 4000)
pA, pB = A[0]/A[1], B[0]/B[1]
p = (A[0]+B[0])/(A[1]+B[1])
z = (pB-pA)/np.sqrt(p*(1-p)*(1/A[1]+1/B[1]))
print("A:", pA, "B:", pB, "z =", round(z,2), "p =", round(2*(1-stats.norm.cdf(abs(z))),4))

# --- RESULTADO ESPERADO ---
# A: 0.05 B: 0.065 z = 2.88 p = 0.004
