# Excel · XL2 · BUSCARV, BUSCARX e INDICE + COINCIDIR
#
# EXPLICADO FÁCIL:
# Buscar el precio de un producto por su código, como buscar un nombre en una agenda.
#
# FÓRMULAS / SINTAXIS:
#   =BUSCARV(x;tabla;col;0)
#   =BUSCARX(x;buscar;retornar)
#   =INDICE(rango;COINCIDIR(x;rango;0))

catalogo = {"P01": ("Lápiz", 0.5), "P02": ("Cuaderno", 2.25), "P03": ("Regla", 1.1)}
for cod in ("P02", "P09"):
    r = catalogo.get(cod)
    print(f"=BUSCARX(\"{cod}\";códigos;precios;\"No existe\") →", r[1] if r else "No existe")
print("COINCIDIR(\"P03\";códigos;0) →", list(catalogo).index("P03") + 1, "(posición)")

# --- RESULTADO ESPERADO ---
# =BUSCARX("P02";códigos;precios;"No existe") → 2.25
# =BUSCARX("P09";códigos;precios;"No existe") → No existe
# COINCIDIR("P03";códigos;0) → 3 (posición)
