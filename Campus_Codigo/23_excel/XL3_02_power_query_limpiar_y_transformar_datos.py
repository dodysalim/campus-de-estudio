# Excel · XL3 · Power Query: limpiar y transformar datos
#
# EXPLICADO FÁCIL:
# Power Query es una aspiradora de datos: importa, limpia y transforma una vez, y
# repite el proceso con un clic cuando llegan datos nuevos.
#
# FÓRMULAS / SINTAXIS:
#   Obtener datos
#   Pasos aplicados
#   unpivot
#   anexar
#   combinar
#   lenguaje M

import pandas as pd
ancho = pd.DataFrame({"Producto": ["A", "B"], "Ene": [10, 20], "Feb": [15, 25]})
largo = ancho.melt(id_vars="Producto", var_name="Mes", value_name="Ventas")   # = Anular dinamización de columnas
print("Antes (ancho):\n", ancho.to_string(index=False), "\n\nDespués (largo, listo para tabla dinámica):\n", largo.to_string(index=False))

# --- RESULTADO ESPERADO ---
# Antes (ancho):
#  Producto  Ene  Feb
#        A   10   15
#        B   20   25
#
# Después (largo, listo para tabla dinámica):
#  Producto Mes  Ventas
#        A Ene      10
#        B Ene      20
#        A Feb      15
#        B Feb      25
