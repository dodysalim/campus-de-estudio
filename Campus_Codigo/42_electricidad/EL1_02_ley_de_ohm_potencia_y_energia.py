# Electricidad · EL1 · Ley de Ohm, potencia y energía
#
# EXPLICADO FÁCIL:
# Si empujas más fuerte (más voltaje), pasa más corriente; si hay más estorbo (más
# resistencia), pasa menos. Y lo que consumes se cobra en kWh.
#
# FÓRMULAS / SINTAXIS:
#   V = I·R
#   P = V·I = I²R = V²/R
#   E = P·t
#   1 kWh = 3,6 MJ

V, R = 120, 24
I = V/R
P = V*I
print("Corriente:", I, "A  Potencia:", P, "W")
horas_mes = 5*30
kwh = P/1000*horas_mes
tarifa = 0.10   # USD/kWh (ejemplo)
print("Consumo mensual:", round(kwh,1), "kWh  Costo ≈", round(kwh*tarifa,2), "USD")

# --- RESULTADO ESPERADO ---
# Corriente: 5.0 A  Potencia: 600.0 W
# Consumo mensual: 90.0 kWh  Costo ≈ 9.0 USD
