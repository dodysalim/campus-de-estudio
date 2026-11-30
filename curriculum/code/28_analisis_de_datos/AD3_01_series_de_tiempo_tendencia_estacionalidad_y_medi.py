# Análisis de Datos · AD3 · Series de tiempo: tendencia, estacionalidad y media móvil
#
# EXPLICADO FÁCIL:
# Las ventas de helados suben cada verano (estacionalidad), crecen año a año
# (tendencia) y tienen días raros (ruido). Separarlos ayuda a entender y predecir.
#
# FÓRMULAS / SINTAXIS:
#   tendencia
#   estacionalidad
#   rolling
#   resample
#   pct_change
#   validación temporal

import pandas as pd, numpy as np
idx = pd.date_range("2026-01-01", periods=12, freq="MS")
v = pd.Series([100,104,98,110,120,118,125,130,128,140,150,148], index=idx)
print(v.rolling(3).mean().round(1).tail(4).to_dict())
print((v.pct_change()*100).round(1).tail(3).tolist())

# --- RESULTADO ESPERADO ---
# {Timestamp('2026-09-01 00:00:00'): 127.7, Timestamp('2026-10-01 00:00:00'): 132.7, Timestamp('2026-11-01 00:00:00'): 139.3, Timestamp('2026-12-01 00:00:00'): 146.0}
# [9.4, 7.1, -1.3]
