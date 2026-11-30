# Tableau · TB2 · Parámetros, conjuntos y acciones
#
# EXPLICADO FÁCIL:
# Dale al usuario controles: un deslizador para elegir la meta o un menú para cambiar
# la medida.
#
# FÓRMULAS / SINTAXIS:
#   parámetro
#   conjunto
#   acción de filtro
#   CASE [Parámetro]

meta = 120                                     # parámetro [Meta]
ventas = {"Ene": 100, "Feb": 130, "Mar": 90}
print("IF SUM([Ventas]) >= [Meta] THEN \"Cumple\" ELSE \"No\" END")
for m, v in ventas.items(): print(m, v, "→", "Cumple" if v >= meta else "No")

# --- RESULTADO ESPERADO ---
# IF SUM([Ventas]) >= [Meta] THEN "Cumple" ELSE "No" END
# Ene 100 → No
# Feb 130 → Cumple
# Mar 90 → No
