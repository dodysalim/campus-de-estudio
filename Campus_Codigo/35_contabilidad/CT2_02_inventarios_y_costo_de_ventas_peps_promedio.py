# Contabilidad · CT2 · Inventarios y costo de ventas: PEPS, promedio
#
# EXPLICADO FÁCIL:
# Si compras el mismo producto a precios distintos, ¿con qué costo registras lo que
# vendes? Depende del método elegido.
#
# FÓRMULAS / SINTAXIS:
#   CV = Inv. inicial + Compras − Inv. final
#   PEPS
#   promedio ponderado
#   rotación = CV/inv. medio

compras = [(100,10.0),(100,12.0),(100,14.0)]      # (unidades, costo unitario)
vendidas = 150
# PEPS
rest, cv = vendidas, 0
for u,c in compras:
    t = min(u, rest); cv += t*c; rest -= t
print("costo de ventas PEPS:", cv)
# promedio ponderado
prom = sum(u*c for u,c in compras)/sum(u for u,_ in compras)
print("costo unitario promedio:", round(prom,2), " costo de ventas promedio:", round(prom*vendidas,2))

# --- RESULTADO ESPERADO ---
# costo de ventas PEPS: 1600.0
# costo unitario promedio: 12.0  costo de ventas promedio: 1800.0
