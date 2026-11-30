# Excel · XL1 · Qué es Excel: libros, hojas y celdas
#
# EXPLICADO FÁCIL:
# Excel es una hoja cuadriculada gigante: cada casilla (celda) guarda un número, un
# texto o una fórmula que calcula sola.
#
# FÓRMULAS / SINTAXIS:
#   celda B3
#   rango B2:B10
#   hoja
#   libro .xlsx
#   Ctrl+flechas

celdas = {"A1": "Producto", "B1": "Precio", "A2": "Lápiz", "B2": 0.5, "A3": "Cuaderno", "B3": 2.25}
for d, v in celdas.items(): print(f"{d:3s} → {v!r}")
print("Rango B2:B3 =", [celdas["B2"], celdas["B3"]])

# --- RESULTADO ESPERADO ---
# A1  → 'Producto'
# B1  → 'Precio'
# A2  → 'Lápiz'
# B2  → 0.5
# A3  → 'Cuaderno'
# B3  → 2.25
# Rango B2:B3 = [0.5, 2.25]
