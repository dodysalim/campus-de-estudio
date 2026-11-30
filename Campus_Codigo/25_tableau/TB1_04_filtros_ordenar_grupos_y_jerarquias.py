# Tableau · TB1 · Filtros, ordenar, grupos y jerarquías
#
# EXPLICADO FÁCIL:
# Mostrar solo lo que importa: un año, una región, los diez mejores.
#
# FÓRMULAS / SINTAXIS:
#   filtros
#   contexto
#   Top N
#   grupos
#   bins
#   jerarquías
#   orden de operaciones

import pandas as pd
df = pd.DataFrame({"Producto": list("ABCDEF"), "Ventas": [50, 300, 120, 80, 220, 10]})
print("Filtro Top 3 por SUM(Ventas):\n", df.nlargest(3, "Ventas").to_string(index=False))
print("\nContenedores (bins) de 100:", pd.cut(df.Ventas, [0, 100, 200, 300]).value_counts().sort_index().to_dict())

# --- RESULTADO ESPERADO ---
# Filtro Top 3 por SUM(Ventas):
#  Producto  Ventas
#        B     300
#        E     220
#        C     120
#
# Contenedores (bins) de 100: {Interval(0, 100, closed='right'): 3, Interval(100, 200, closed='right'): 1, Interval(200, 300, closed='right'): 2}
