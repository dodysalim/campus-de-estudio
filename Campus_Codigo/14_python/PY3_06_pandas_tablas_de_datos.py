# Python · PY3 · pandas: tablas de datos
#
# EXPLICADO FÁCIL:
# pandas es Excel con superpoderes dentro de Python: manejas tablas de miles o
# millones de filas con unas pocas líneas. Una Serie es una columna y un DataFrame es
# la tabla completa.
#
# FÓRMULAS / SINTAXIS:
#   import pandas as pd
#   pd.read_csv("a.csv")
#   df.head()
#   df["col"]
#   df[df.col > 3]
#   df.groupby("col")["x"].sum()

import pandas as pd
df = pd.DataFrame({
    "producto": ["Laptop", "Mouse", "Laptop", "Silla"],
    "ciudad": ["Quito", "Quito", "Guayaquil", "Cuenca"],
    "ventas": [800, 15, 800, 60],
})
print(df)
print(df[df["ventas"] > 50])
print(df.groupby("producto")["ventas"].sum())

# --- RESULTADO ESPERADO ---
#   producto     ciudad  ventas
# 0   Laptop      Quito     800
# 1    Mouse      Quito      15
# 2   Laptop  Guayaquil     800
# 3    Silla     Cuenca      60
#   producto     ciudad  ventas
# 0   Laptop      Quito     800
# 2   Laptop  Guayaquil     800
# 3    Silla     Cuenca      60
# producto
# Laptop    1600
# Mouse       15
# Silla       60
# Name: ventas, dtype: int64
