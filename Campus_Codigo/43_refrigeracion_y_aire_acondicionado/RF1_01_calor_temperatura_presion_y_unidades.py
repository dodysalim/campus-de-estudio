# Refrigeración y Aire Acondicionado · RF1 · Calor, temperatura, presión y unidades
#
# EXPLICADO FÁCIL:
# Refrigerar no es 'fabricar frío': es sacar calor de un lugar y llevarlo a otro. El
# frío es solo la ausencia de calor.
#
# FÓRMULAS / SINTAXIS:
#   Q = m·c·ΔT
#   Q = m·L
#   1 TR = 12 000 BTU/h = 3,517 kW
#   P_abs = P_man + P_atm

m, c, dT = 50, 4.186, 25 - 4        # enfriar 50 kg de agua de 25 a 4 °C
Q = m*c*dT
print("Calor a retirar:", round(Q), "kJ =", round(Q/3600,2), "kWh")
print("Hielo: fundir 10 kg necesita", 10*334, "kJ")
kW = 3.517
print("1 TR =", kW, "kW =", round(kW*3412.14), "BTU/h")
print("40 psig son", 40+14.7, "psia")

# --- RESULTADO ESPERADO ---
# Calor a retirar: 4395 kJ = 1.22 kWh
# Hielo: fundir 10 kg necesita 3340 kJ
# 1 TR = 3.517 kW = 12000 BTU/h
# 40 psig son 54.7 psia
