# Tableau · TB2 · Uniones, relaciones y combinación de datos
#
# EXPLICADO FÁCIL:
# Cuando los datos están en varias tablas (ventas, clientes, productos) hay que
# conectarlas.
#
# FÓRMULAS / SINTAXIS:
#   relaciones
#   join (interna/izq/der/completa)
#   union
#   blending
#   granularidad

import pandas as pd
ventas = pd.DataFrame({"id": [1, 1, 2, 4], "monto": [100, 50, 80, 30]})
clientes = pd.DataFrame({"id": [1, 2, 3], "nombre": ["Ana", "Luis", "Eva"]})
print("Unión izquierda (ventas ⟕ clientes):\n", ventas.merge(clientes, on="id", how="left").to_string(index=False))
print("\nUnión interna:\n", ventas.merge(clientes, on="id").to_string(index=False))

# --- RESULTADO ESPERADO ---
# Unión izquierda (ventas ⟕ clientes):
#   id  monto nombre
#   1    100    Ana
#   1     50    Ana
#   2     80   Luis
#   4     30    NaN
#
# Unión interna:
#   id  monto nombre
#   1    100    Ana
#   1     50    Ana
#   2     80   Luis
