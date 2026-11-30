# Tableau · TB1 · Conectar datos: dimensiones y medidas
#
# EXPLICADO FÁCIL:
# Tableau separa tus columnas en dos tipos: las que describen (producto, ciudad) y las
# que se miden (ventas, cantidad).
#
# FÓRMULAS / SINTAXIS:
#   dimensión (azul)
#   medida (verde)
#   discreto vs continuo
#   vivo vs extracto (.hyper)

import pandas as pd
df = pd.DataFrame({"Region": ["Sierra", "Costa", "Sierra", "Costa"], "Producto": ["A", "A", "B", "B"], "Ventas": [100, 150, 80, 120]})
print("Dimensiones: Region, Producto   Medida: Ventas")
print("\nArrastrar Region a Filas y Ventas a Columnas →  SUM(Ventas) por Region:\n", df.groupby("Region").Ventas.sum().to_string())

# --- RESULTADO ESPERADO ---
# Dimensiones: Region, Producto   Medida: Ventas
#
# Arrastrar Region a Filas y Ventas a Columnas →  SUM(Ventas) por Region:
#  Region
# Costa     270
# Sierra    180
