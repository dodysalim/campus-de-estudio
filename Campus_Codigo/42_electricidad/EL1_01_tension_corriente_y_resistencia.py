# Electricidad · EL1 · Tensión, corriente y resistencia
#
# EXPLICADO FÁCIL:
# Piensa en el agua de una manguera: la presión es la tensión, el caudal es la
# corriente y lo angosta que está la manguera es la resistencia.
#
# FÓRMULAS / SINTAXIS:
#   I = Q/t
#   V = W/Q
#   R = ρ·L/S
#   1 A = 1 C/s
#   1 V = 1 J/C

rho = 0.0172      # Ω·mm²/m, cobre
L, S = 50, 2.5    # 50 m de cable de 2,5 mm²
R = rho*L/S
print("Resistencia del cable:", round(R,3), "Ω")
Q, t = 12, 4
print("Corriente si pasan 12 C en 4 s:", Q/t, "A")

# --- RESULTADO ESPERADO ---
# Resistencia del cable: 0.344 Ω
# Corriente si pasan 12 C en 4 s: 3.0 A
