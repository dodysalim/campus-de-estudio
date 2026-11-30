# Reparación de Computadoras · PC4 · Portátiles: batería, pantalla y teclado
#
# EXPLICADO FÁCIL:
# El portátil es una computadora apretada: poco espacio, mucho calor y piezas
# específicas de cada modelo.
#
# FÓRMULAS / SINTAXIS:
#   Autonomía (h) = Wh / W
#   ciclos de carga

wh = 56
for w, uso in [(8,"lectura"), (15,"oficina"), (35,"juegos")]:
    print(uso, ":", round(wh/w,1), "horas")
cap_actual, cap_diseno = 38, 56
print("Salud de la batería:", round(cap_actual/cap_diseno*100), "%")

# --- RESULTADO ESPERADO ---
# lectura : 7.0 horas
# oficina : 3.7 horas
# juegos : 1.6 horas
# Salud de la batería: 68 %
