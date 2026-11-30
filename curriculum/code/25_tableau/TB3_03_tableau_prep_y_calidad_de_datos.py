# Tableau · TB3 · Tableau Prep y calidad de datos
#
# EXPLICADO FÁCIL:
# Antes de graficar, hay que limpiar. Prep lo hace de forma visual con un flujo de
# pasos.
#
# FÓRMULAS / SINTAXIS:
#   flujo
#   limpiar
#   unir
#   pivotar
#   salida
#   Prep Conductor

import pandas as pd
d = pd.DataFrame({"Ciudad": ["Quito ", "quito", "QUITO", "Cuenca", None], "Ventas": [10, 20, 5, 7, 3]})
d["Ciudad"] = d.Ciudad.str.strip().str.title()                # paso: limpiar y agrupar valores
print("Después del paso de limpieza:\n", d.groupby("Ciudad", dropna=False).Ventas.sum().to_string())

# --- RESULTADO ESPERADO ---
# Después del paso de limpieza:
#  Ciudad
# Cuenca     7
# Quito     35
# NaN        3
