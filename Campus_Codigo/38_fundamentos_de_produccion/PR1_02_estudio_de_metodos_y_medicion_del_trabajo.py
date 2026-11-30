# Fundamentos de Producción · PR1 · Estudio de métodos y medición del trabajo
#
# EXPLICADO FÁCIL:
# Antes de hacer más rápido hay que medir cuánto tarda cada paso y quitar lo que
# sobra.
#
# FÓRMULAS / SINTAXIS:
#   TN = TO·ritmo
#   TE = TN·(1+suplementos)
#   diagrama de flujo

import numpy as np
med = [1.2, 1.1, 1.3, 1.2, 1.15]
TO = np.mean(med); ritmo = 1.05; sup = 0.14
TN = TO*ritmo; TE = TN*(1+sup)
print("tiempo observado:", round(float(TO),3), " normal:", round(float(TN),3), " estándar:", round(float(TE),3), "min")
print("producción por hora (estándar):", round(60/TE,1))

# --- RESULTADO ESPERADO ---
# tiempo observado: 1.19  normal: 1.25  estándar: 1.424 min
# producción por hora (estándar): 42.1
