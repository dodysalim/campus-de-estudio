# Refrigeración y Aire Acondicionado · RF4 · Aire acondicionado: split e inverter
#
# EXPLICADO FÁCIL:
# Un aire acondicionado es una nevera 'al revés': saca el calor de la habitación y lo
# bota afuera, y además controla la humedad.
#
# FÓRMULAS / SINTAXIS:
#   EER = BTU/h ÷ W
#   COP = EER/3,412
#   split: interior + exterior

btu, watts = 12000, 1100
EER = btu/watts
print("EER:", round(EER,2), "  COP:", round(EER/3.412,2))
horas, tarifa = 8*30, 0.10
kwh = watts/1000*horas
print("Consumo mensual:", round(kwh), "kWh  →", round(kwh*tarifa,1), "USD")

# --- RESULTADO ESPERADO ---
# EER: 10.91   COP: 3.2
# Consumo mensual: 264 kWh  → 26.4 USD
