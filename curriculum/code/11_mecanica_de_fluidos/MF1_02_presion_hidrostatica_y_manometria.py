# Mecánica de Fluidos · MF1 · Presión hidrostática y manometría
#
# EXPLICADO FÁCIL:
# Al bucear, sientes más presión a más profundidad porque encima hay más agua. La
# presión depende de la profundidad, no del ancho del recipiente.
#
# FÓRMULAS / SINTAXIS:
#   P = P₀ + ρgh
#   P_abs = P_man + P_atm
#   F₂/F₁ = A₂/A₁
#   ΔP = ρgΔh

rho, g, Patm = 1000, 9.81, 101325
h = 30
Pman = rho*g*h
print("presión manométrica a 30 m:", round(Pman/1000,1), "kPa")
print("presión absoluta:", round((Pman+Patm)/1000,1), "kPa ≈", round((Pman+Patm)/Patm,2), "atm")
A1, A2, F1 = 0.01, 0.5, 200
print("prensa hidráulica: F2 =", F1*A2/A1, "N")

# --- RESULTADO ESPERADO ---
# presión manométrica a 30 m: 294.3 kPa
# presión absoluta: 395.6 kPa ≈ 3.9 atm
# prensa hidráulica: F2 = 10000.0 N
