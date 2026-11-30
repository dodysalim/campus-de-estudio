# Contabilidad · CT1 · Cuentas, partida doble y catálogo de cuentas
#
# EXPLICADO FÁCIL:
# Cada hecho tiene dos caras: si compras un escritorio con efectivo, ganas un
# escritorio y pierdes efectivo. La partida doble registra ambas caras.
#
# FÓRMULAS / SINTAXIS:
#   Debe = Haber
#   Activo/Gasto: + Debe
#   Pasivo/Patrimonio/Ingreso: + Haber
#   cuenta T

def asiento(movs):
    d = sum(v for c,v,l in movs if l=="D"); h = sum(v for c,v,l in movs if l=="H")
    return "cuadra" if round(d-h,2)==0 else f"descuadre {d-h}"
# Compra de un escritorio por $300 pagado en efectivo
print(asiento([("Muebles",300,"D"),("Caja",300,"H")]))
# Venta de contado $200 + IVA 15 %
print(asiento([("Caja",230,"D"),("Ventas",200,"H"),("IVA por pagar",30,"H")]))

# --- RESULTADO ESPERADO ---
# cuadra
# cuadra
