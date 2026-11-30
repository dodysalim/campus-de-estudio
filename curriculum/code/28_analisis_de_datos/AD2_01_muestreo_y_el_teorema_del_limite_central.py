# Análisis de Datos · AD2 · Muestreo y el teorema del límite central
#
# EXPLICADO FÁCIL:
# No hace falta probar toda la sopa para saber si tiene sal: una cucharada bien
# mezclada basta. Esa cucharada es la muestra.
#
# FÓRMULAS / SINTAXIS:
#   EE = σ/√n
#   TLC
#   muestreo aleatorio / estratificado
#   sesgo de selección

import numpy as np
rng = np.random.default_rng(0)
pobl = rng.exponential(10, 100000)
medias = [rng.choice(pobl, 50).mean() for _ in range(2000)]
print("media poblacional:", round(pobl.mean(),2))
print("media de medias:", round(np.mean(medias),2))
print("EE observado:", round(np.std(medias),2), "teórico:", round(pobl.std()/50**.5,2))

# --- RESULTADO ESPERADO ---
# media poblacional: 9.97
# media de medias: 9.96
# EE observado: 1.41 teórico: 1.42
