# Análisis de Datos · AD1 · Valores faltantes: detectar y tratar
#
# EXPLICADO FÁCIL:
# Si a una encuesta le faltan respuestas, puedes ignorar esas filas, rellenar con un
# valor razonable o preguntar de nuevo. Cada opción tiene consecuencias.
#
# FÓRMULAS / SINTAXIS:
#   dropna
#   fillna
#   imputación por mediana / grupo
#   MCAR / MAR / MNAR
#   indicador de faltante

import pandas as pd
df = pd.DataFrame({"depto":["A","A","B","B","B"],"sueldo":[500,None,700,None,800]})
df["sueldo_med"] = df["sueldo"].fillna(df["sueldo"].median())
df["sueldo_grupo"] = df["sueldo"].fillna(df.groupby("depto")["sueldo"].transform("median"))
print(df)

# --- RESULTADO ESPERADO ---
#   depto  sueldo  sueldo_med  sueldo_grupo
# 0     A   500.0       500.0         500.0
# 1     A     NaN       700.0         500.0
# 2     B   700.0       700.0         700.0
# 3     B     NaN       700.0         750.0
# 4     B   800.0       800.0         800.0
