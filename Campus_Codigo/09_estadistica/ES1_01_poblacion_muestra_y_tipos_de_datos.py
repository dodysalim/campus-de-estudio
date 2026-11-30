# Estadística · ES1 · Población, muestra y tipos de datos
#
# EXPLICADO FÁCIL:
# Para saber si una sopa tiene sal no te la tomas toda: pruebas una cucharada. La sopa
# es la población y la cucharada es la muestra.
#
# FÓRMULAS / SINTAXIS:
#   parámetro (μ, σ) vs estadístico (x̄, s)
#   muestreo aleatorio / estratificado
#   sesgo

import numpy as np
rng = np.random.default_rng(0)
poblacion = rng.normal(170, 10, 100000)          # estaturas
muestra = rng.choice(poblacion, 100, replace=False)
print("parámetro μ =", round(poblacion.mean(),2), "  estadístico x̄ =", round(muestra.mean(),2))

# --- RESULTADO ESPERADO ---
# parámetro μ = 169.99   estadístico x̄ = 169.37
