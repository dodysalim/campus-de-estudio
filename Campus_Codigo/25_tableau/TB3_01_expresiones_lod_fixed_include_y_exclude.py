# Tableau · TB3 · Expresiones LOD: FIXED, INCLUDE y EXCLUDE
#
# EXPLICADO FÁCIL:
# A veces quieres un cálculo a un nivel distinto del que muestra la vista: «las ventas
# totales del cliente», aunque el gráfico esté por producto.
#
# FÓRMULAS / SINTAXIS:
#   {FIXED [dim] : SUM()}
#   {INCLUDE}
#   {EXCLUDE}
#   primera compra
#   % del total

import pandas as pd
df = pd.DataFrame({"Cliente": ["Ana", "Ana", "Luis", "Luis", "Luis"], "Producto": ["A", "B", "A", "B", "B"], "Ventas": [100, 50, 80, 20, 30], "Fecha": pd.to_datetime(["2026-01-05", "2026-02-10", "2026-01-20", "2026-03-01", "2026-03-15"])})
df["Ventas_cliente"] = df.groupby("Cliente").Ventas.transform("sum")      # {FIXED [Cliente] : SUM([Ventas])}
df["Primera_compra"] = df.groupby("Cliente").Fecha.transform("min")     # {FIXED [Cliente] : MIN([Fecha])}
df["% del cliente"] = (df.Ventas / df.Ventas_cliente * 100).round(1)
print(df[["Cliente", "Producto", "Ventas", "Ventas_cliente", "Primera_compra", "% del cliente"]].to_string(index=False))

# --- RESULTADO ESPERADO ---
# Cliente Producto  Ventas  Ventas_cliente Primera_compra  % del cliente
#     Ana        A     100             150     2026-01-05           66.7
#     Ana        B      50             150     2026-01-05           33.3
#    Luis        A      80             130     2026-01-20           61.5
#    Luis        B      20             130     2026-01-20           15.4
#    Luis        B      30             130     2026-01-20           23.1
