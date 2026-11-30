# Fundamentos de Producción · PR2 · Pronóstico de la demanda
#
# EXPLICADO FÁCIL:
# Para saber cuánto producir, primero hay que estimar cuánto se va a vender.
#
# FÓRMULAS / SINTAXIS:
#   F_{t+1} = αA_t + (1−α)F_t
#   MAD
#   MAPE
#   promedio móvil

import numpy as np
d = np.array([120,130,125,140,150,145])
al = 0.4
F = [d[0]]
for a in d[:-1]: F.append(al*a + (1-al)*F[-1])
F = np.array(F)
print("pronóstico suavizado:", np.round(F,1))
print("MAD:", round(float(np.mean(abs(d-F))),2), " MAPE:", round(float(np.mean(abs(d-F)/d)*100),2), "%")
print("próximo periodo:", round(float(al*d[-1]+(1-al)*F[-1]),1))

# --- RESULTADO ESPERADO ---
# pronóstico suavizado: [120.  120.  124.  124.4 130.6 138.4]
# MAD: 8.76  MAPE: 6.18 %
# próximo periodo: 141.0
