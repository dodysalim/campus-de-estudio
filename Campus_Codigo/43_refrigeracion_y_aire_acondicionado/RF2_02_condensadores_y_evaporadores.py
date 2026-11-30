# Refrigeración y Aire Acondicionado · RF2 · Condensadores y evaporadores
#
# EXPLICADO FÁCIL:
# Son dos intercambiadores de calor: uno suelta el calor al aire de afuera, el otro lo
# recoge de lo que quieres enfriar.
#
# FÓRMULAS / SINTAXIS:
#   Q = U·A·ΔT
#   temperatura de condensación ≈ T aire + 10 a 20 K

U, A = 35, 12            # W/m²K, m² (ejemplo)
T_cond, T_aire = 45, 32
Q = U*A*(T_cond-T_aire)
print("Calor cedido:", round(Q), "W =", round(Q/1000,2), "kW")
U_sucio = 0.6*U
print("Con el condensador sucio (U 40 % menor):", round(U_sucio*A*(T_cond-T_aire)), "W")

# --- RESULTADO ESPERADO ---
# Calor cedido: 5460 W = 5.46 kW
# Con el condensador sucio (U 40 % menor): 3276 W
