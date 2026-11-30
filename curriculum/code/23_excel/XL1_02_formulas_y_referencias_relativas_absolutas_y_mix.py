# Excel · XL1 · Fórmulas y referencias: relativas, absolutas y mixtas
#
# EXPLICADO FÁCIL:
# Una fórmula empieza con = y calcula con otras celdas. Si cambias un dato, el
# resultado se actualiza solo.
#
# FÓRMULAS / SINTAXIS:
#   =B2*C2
#   =B2*$F$1
#   $ ancla
#   & une texto
#   #¡DIV/0!

precios = [10, 20, 30]; iva = 0.15           # iva sería la celda anclada $F$1
for i, p in enumerate(precios, 2):
    print(f"fila {i}:  =B{i}*(1+$F$1)  →", round(p * (1 + iva), 2))

# --- RESULTADO ESPERADO ---
# fila 2:  =B2*(1+$F$1)  → 11.5
# fila 3:  =B3*(1+$F$1)  → 23.0
# fila 4:  =B4*(1+$F$1)  → 34.5
