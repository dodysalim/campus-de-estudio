# Google Sheets · GS2 · Tablas dinámicas, gráficos y segmentadores
#
# EXPLICADO FÁCIL:
# Resumes miles de filas arrastrando campos y obtienes un gráfico en segundos.
#
# FÓRMULAS / SINTAXIS:
#   Tabla dinámica
#   Filas
#   Valores
#   segmentador
#   gráficos
#   Explorar

import pandas as pd
df = pd.DataFrame({"Ciudad": ["Quito","Cuenca","Quito","Guayaquil","Cuenca"], "Ventas": [100, 80, 150, 200, 90]})
print(df.groupby("Ciudad").Ventas.agg(["sum", "count", "mean"]).round(1).to_string())

# --- RESULTADO ESPERADO ---
#            sum  count   mean
# Ciudad
# Cuenca     170      2   85.0
# Guayaquil  200      1  200.0
# Quito      250      2  125.0
