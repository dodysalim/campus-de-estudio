# Tableau · TB2 · Gráficos avanzados: mapas, dispersión, doble eje y mapas de calor
#
# EXPLICADO FÁCIL:
# Cuando una barra no alcanza: mapas por provincia, burbujas, comparaciones entre dos
# medidas.
#
# FÓRMULAS / SINTAXIS:
#   mapa coroplético
#   dispersión
#   doble eje
#   mapa de calor
#   línea de referencia

import pandas as pd, numpy as np
rng = np.random.default_rng(1)
df = pd.DataFrame({"Ventas": rng.integers(50, 500, 8)}); df["Utilidad"] = (df.Ventas * rng.uniform(.05, .3, 8)).round(0)
print("Correlación Ventas–Utilidad (dispersión):", round(df.Ventas.corr(df.Utilidad), 2))

# --- RESULTADO ESPERADO ---
# Correlación Ventas–Utilidad (dispersión): 0.91
