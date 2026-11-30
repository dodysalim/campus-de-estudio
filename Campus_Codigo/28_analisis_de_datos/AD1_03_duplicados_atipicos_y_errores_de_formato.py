# Análisis de Datos · AD1 · Duplicados, atípicos y errores de formato
#
# EXPLICADO FÁCIL:
# Dos clientes iguales con la misma factura inflan los ingresos; un sueldo de 99 999
# 999 arruina el promedio. Hay que detectarlos y decidir.
#
# FÓRMULAS / SINTAXIS:
#   duplicated
#   IQR: Q1−1,5·IQR, Q3+1,5·IQR
#   z = (x−μ)/σ
#   str.strip
#   to_datetime
#   to_numeric

import pandas as pd
s = pd.Series([10,12,11,13,12,95])
q1,q3 = s.quantile([.25,.75]); iqr = q3-q1
print("límites:", q1-1.5*iqr, q3+1.5*iqr)
print("atípicos:", s[(s<q1-1.5*iqr)|(s>q3+1.5*iqr)].tolist())
c = pd.Series([" Quito","quito ","QUITO"]).str.strip().str.title()
print(c.unique())

# --- RESULTADO ESPERADO ---
# límites: 9.0 15.0
# atípicos: [95]
# <StringArray>
# ['Quito']
# Length: 1, dtype: str
