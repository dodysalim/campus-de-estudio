# Mecánica de Fluidos · MF2 · Ecuación general de la energía: bombas y turbinas
#
# EXPLICADO FÁCIL:
# Bernoulli no incluye la bomba que empuja el agua ni la fricción que la frena. La
# ecuación de la energía suma esas ayudas y pérdidas.
#
# FÓRMULAS / SINTAXIS:
#   H_bomba = ΔP/γ + Δv²/2g + Δz + h_L
#   P_hid = γ Q H
#   P_eje = P_hid/η

g, rho = 9.81, 1000
Q, H, eta = 0.02, 35, 0.70
P_hid = rho*g*Q*H
print("potencia hidráulica:", round(P_hid), "W")
print("potencia al eje:", round(P_hid/eta), "W =", round(P_hid/eta/745.7,2), "hp")

# --- RESULTADO ESPERADO ---
# potencia hidráulica: 6867 W
# potencia al eje: 9810 W = 13.16 hp
