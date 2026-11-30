# Fundamentos de Ciencia de Datos · CD2 · Correlación y relación entre variables
#
# EXPLICADO FÁCIL:
# Más helados vendidos coincide con más ahogados en la playa. ¿Los helados ahogan? No:
# el calor aumenta ambos. Correlación no es causalidad.
#
# FÓRMULAS / SINTAXIS:
#   r = cov(X,Y)/(σx·σy)
#   −1 ≤ r ≤ 1
#   correlación ≠ causalidad

import numpy as np
horas = np.array([1,2,3,4,5,6])
nota = np.array([52,58,63,70,74,81])
print("r =", round(np.corrcoef(horas, nota)[0,1], 3))
print("r² =", round(np.corrcoef(horas, nota)[0,1]**2, 3))

# --- RESULTADO ESPERADO ---
# r = 0.998
# r² = 0.997
