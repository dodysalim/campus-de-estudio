# Fundamentos de Ciencia de Datos · CD1 · Tipos de datos y de variables
#
# EXPLICADO FÁCIL:
# No es lo mismo medir con una regla (estatura) que contar personas o preguntar el
# color favorito. El tipo de dato decide qué cuentas y gráficos tienen sentido.
#
# FÓRMULAS / SINTAXIS:
#   Cuantitativa (continua / discreta)
#   Cualitativa (nominal / ordinal)
#   escalas nominal, ordinal, intervalo, razón

import pandas as pd
df = pd.DataFrame({"edad":[23,31,45],"ciudad":["Quito","Cuenca","Quito"],"nivel":["medio","alto","bajo"]})
df["ciudad"] = df["ciudad"].astype("category")
df["nivel"] = pd.Categorical(df["nivel"], categories=["bajo","medio","alto"], ordered=True)
print(df.dtypes)
print(df["nivel"].max())

# --- RESULTADO ESPERADO ---
# edad         int64
# ciudad    category
# nivel     category
# dtype: object
# alto
