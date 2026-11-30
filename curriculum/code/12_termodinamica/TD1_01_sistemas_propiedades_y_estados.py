# Termodinámica · TD1 · Sistemas, propiedades y estados
#
# EXPLICADO FÁCIL:
# Para estudiar la energía, primero dibujas una frontera imaginaria alrededor de lo
# que te interesa (una olla, un motor) y miras qué entra y qué sale.
#
# FÓRMULAS / SINTAXIS:
#   T(K) = T(°C) + 273,15
#   P_abs = P_man + P_atm
#   sistema cerrado / abierto / aislado
#   intensiva / extensiva

T_C = 25
print("T =", T_C + 273.15, "K")
P_man, P_atm = 250, 101.325   # kPa
print("presión absoluta:", P_man + P_atm, "kPa")
m, V = 2.0, 1.6
print("volumen específico:", V/m, "m³/kg  densidad:", m/V, "kg/m³")

# --- RESULTADO ESPERADO ---
# T = 298.15 K
# presión absoluta: 351.325 kPa
# volumen específico: 0.8 m³/kg  densidad: 1.25 kg/m³
