# Python · PY3 · Mini proyecto: analizar ventas
#
# EXPLICADO FÁCIL:
# Ahora juntas todo: cargas datos, los limpias, haces cuentas y cuentas la historia.
# Es como hacer un pastel completo después de aprender a batir, hornear y decorar por
# separado.
#
# FÓRMULAS / SINTAXIS:
#   read_csv → limpiar → columna nueva → groupby → resumen → gráfico

import pandas as pd
ventas = pd.DataFrame({
    "mes": ["Ene", "Ene", "Feb", "Feb", "Mar"],
    "producto": ["A", "B", "A", "B", "A"],
    "unidades": [10, 5, 12, None, 20],
    "precio": [3.0, 8.0, 3.0, 8.0, 3.0],
})
ventas["unidades"] = ventas["unidades"].fillna(0)
ventas["total"] = ventas["unidades"] * ventas["precio"]
resumen = ventas.groupby("mes")["total"].sum()
print(resumen)
print("Total general:", ventas["total"].sum())

# --- RESULTADO ESPERADO ---
# mes
# Ene    70.0
# Feb    36.0
# Mar    60.0
# Name: total, dtype: float64
# Total general: 166.0
