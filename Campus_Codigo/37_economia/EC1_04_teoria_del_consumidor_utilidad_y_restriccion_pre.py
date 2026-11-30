# Economía · EC1 · Teoría del consumidor: utilidad y restricción presupuestaria
#
# EXPLICADO FÁCIL:
# Con tu sueldo compras lo que más te satisface. Cada dólar extra de comida te da
# menos gusto que el anterior: utilidad marginal decreciente.
#
# FÓRMULAS / SINTAXIS:
#   UMgx/Px = UMgy/Py
#   Px·x + Py·y = I
#   Cobb–Douglas U = x^a y^(1−a)

Px, Py, I, a = 2.0, 4.0, 120.0, 0.6
x = a*I/Px; y = (1-a)*I/Py
print("óptimo Cobb–Douglas: x =", x, " y =", y, " gasto =", Px*x+Py*y)
print("utilidad:", round(x**a*y**(1-a),2))

# --- RESULTADO ESPERADO ---
# óptimo Cobb–Douglas: x = 36.0  y = 12.0  gasto = 120.0
# utilidad: 23.2
