# Contabilidad · CT3 · Contabilidad de costos y punto de equilibrio
#
# EXPLICADO FÁCIL:
# Para fijar el precio de un producto necesitas saber cuánto cuesta producirlo y
# cuántas unidades debes vender para empezar a ganar.
#
# FÓRMULAS / SINTAXIS:
#   PE = CF/(p − cv)
#   margen de contribución = p − cv
#   margen de seguridad
#   CIF
#   ABC

p, cv, CF = 25.0, 15.0, 8000.0
mc = p - cv
PE = CF/mc
print("margen de contribución:", mc, " punto de equilibrio:", PE, "unidades =", PE*p, "dólares")
for q in (600, 800, 1000): print(f"ventas {q} u → utilidad {q*mc-CF:.0f}")

# --- RESULTADO ESPERADO ---
# margen de contribución: 10.0  punto de equilibrio: 800.0 unidades = 20000.0 dólares
# ventas 600 u → utilidad -2000
# ventas 800 u → utilidad 0
# ventas 1000 u → utilidad 2000
