# Excel · XL2 · Tablas dinámicas
#
# EXPLICADO FÁCIL:
# La herramienta estrella: resume miles de filas arrastrando campos, sin escribir
# fórmulas.
#
# FÓRMULAS / SINTAXIS:
#   Filas
#   Columnas
#   Valores
#   Filtros
#   segmentación
#   Alt+F5

import pandas as pd
df = pd.DataFrame({"Ciudad": ["Quito", "Quito", "Cuenca", "Guayaquil", "Cuenca", "Guayaquil"], "Producto": ["A", "B", "A", "A", "B", "B"], "Ventas": [100, 150, 80, 200, 90, 120]})
print(pd.pivot_table(df, index="Ciudad", columns="Producto", values="Ventas", aggfunc="sum", margins=True, margins_name="Total"))

# --- RESULTADO ESPERADO ---
# Producto     A    B  Total
# Ciudad
# Cuenca      80   90    170
# Guayaquil  200  120    320
# Quito      100  150    250
# Total      380  360    740
