# Ciencia de Datos · 13 · Python para datos: NumPy y pandas
#
# EXPLICADO FÁCIL:
# pandas es como un Excel que se controla con código y que no se cuelga con un millón
# de filas. Lees un archivo, filtras, agrupas y calculas con pocas líneas, y puedes
# repetir el proceso todos los días con un clic.
#
# FÓRMULAS / SINTAXIS:
#   pd.read_csv()
#   df.head()
#   df.describe()
#   df[df.col > 5]
#   df.groupby("col").agg(...)
#   pd.merge(a, b, on="id")

import pandas as pd
df = pd.read_csv("ventas.csv")
df.groupby("region")["total"].sum().sort_values(ascending=False)
