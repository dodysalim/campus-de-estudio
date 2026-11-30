# Tableau · TB1 · Primeros gráficos: barras, líneas y Mostrarme
#
# EXPLICADO FÁCIL:
# Arrastras Mes a Columnas y Ventas a Filas, y Tableau dibuja una línea. Así de fácil.
#
# FÓRMULAS / SINTAXIS:
#   barras = comparar
#   línea = tendencia
#   dispersión = relación
#   Mostrarme
#   marcas

import pandas as pd
m = pd.Series({"Ene": 100, "Feb": 120, "Mar": 95, "Abr": 150}, name="Ventas")
print("Línea (Mes continuo × SUM(Ventas)):")
for k, v in m.items(): print(f"{k}  {'#' * (v // 10)} {v}")

# --- RESULTADO ESPERADO ---
# Línea (Mes continuo × SUM(Ventas)):
# Ene  ########## 100
# Feb  ############ 120
# Mar  ######### 95
# Abr  ############### 150
