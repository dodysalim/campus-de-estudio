# Análisis de Datos · AD1 · Cargar y explorar un conjunto de datos (EDA)
#
# EXPLICADO FÁCIL:
# Antes de cocinar, abres la nevera y miras qué hay. El análisis exploratorio (EDA) es
# abrir la nevera de los datos: tamaño, tipos, faltantes y rarezas.
#
# FÓRMULAS / SINTAXIS:
#   shape
#   info
#   describe
#   value_counts
#   isna().sum()
#   nunique
#   sample

import pandas as pd
df = pd.DataFrame({"ciudad":["Quito","Guayaquil","Quito","Cuenca","Quito"],"monto":[120.5,80.0,None,45.2,300.0]})
print(df.shape)
print(df.isna().sum().to_dict())
print(df["ciudad"].value_counts().to_dict())
print(df["monto"].describe().round(2).to_dict())

# --- RESULTADO ESPERADO ---
# (5, 2)
# {'ciudad': 0, 'monto': 1}
# {'Quito': 3, 'Guayaquil': 1, 'Cuenca': 1}
# {'count': 4.0, 'mean': 136.43, 'std': 113.31, 'min': 45.2, '25%': 71.3, '50%': 100.25, '75%': 165.38, 'max': 300.0}
