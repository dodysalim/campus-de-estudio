# Excel · XL1 · Gráficos en Excel
#
# EXPLICADO FÁCIL:
# Un buen gráfico responde una pregunta de un vistazo: ¿quién vende más? ¿sube o baja?
#
# FÓRMULAS / SINTAXIS:
#   columnas = comparar
#   líneas = tiempo
#   circular = partes
#   dispersión = relación

datos = {"Ene": 100, "Feb": 120, "Mar": 90, "Abr": 150}
mx = max(datos.values())
for k, v in datos.items(): print(f"{k} {'█' * int(v / mx * 30)} {v}")
print("→ un gráfico de columnas permite comparar de un vistazo.")

# --- RESULTADO ESPERADO ---
# Ene ████████████████████ 100
# Feb ████████████████████████ 120
# Mar ██████████████████ 90
# Abr ██████████████████████████████ 150
# → un gráfico de columnas permite comparar de un vistazo.
