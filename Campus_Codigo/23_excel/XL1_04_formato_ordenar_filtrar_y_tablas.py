# Excel · XL1 · Formato, ordenar, filtrar y tablas
#
# EXPLICADO FÁCIL:
# Los datos ordenados y bien presentados se entienden de un vistazo.
#
# FÓRMULAS / SINTAXIS:
#   Ctrl+T (tabla)
#   Ctrl+Shift+L (filtro)
#   inmovilizar paneles
#   formato de número

import pandas as pd
df = pd.DataFrame({"Producto": ["A", "B", "C", "D"], "Ciudad": ["Quito", "Guayaquil", "Quito", "Cuenca"], "Ventas": [120, 300, 80, 150]})
print("Filtro Ciudad = Quito:\n", df[df.Ciudad == "Quito"].to_string(index=False))
print("\nOrdenado por Ventas (mayor a menor):\n", df.sort_values("Ventas", ascending=False).to_string(index=False))

# --- RESULTADO ESPERADO ---
# Filtro Ciudad = Quito:
#  Producto Ciudad  Ventas
#        A  Quito     120
#        C  Quito      80
#
# Ordenado por Ventas (mayor a menor):
#  Producto    Ciudad  Ventas
#        B Guayaquil     300
#        D    Cuenca     150
#        A     Quito     120
#        C     Quito      80
