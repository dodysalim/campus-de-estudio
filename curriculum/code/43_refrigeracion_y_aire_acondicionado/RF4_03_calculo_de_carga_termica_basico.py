# Refrigeración y Aire Acondicionado · RF4 · Cálculo de carga térmica básico
#
# EXPLICADO FÁCIL:
# Antes de elegir un equipo hay que saber cuánto calor entra al local: paredes, techo,
# ventanas, gente, luces y aparatos.
#
# FÓRMULAS / SINTAXIS:
#   Q = U·A·ΔT
#   Q = m·c·ΔT
#   Q_total = Σ ganancias
#   margen 10–20 %

area = 20          # m²
btu_m2 = 600       # regla práctica
print("Estimación gruesa:", area*btu_m2, "BTU/h")
gente, w_persona, luces, equipos = 3, 110, 200, 300
Qint = gente*w_persona + luces + equipos
print("Calor interno:", Qint, "W =", round(Qint*3.412), "BTU/h")
U, A, dT = 1.8, 45, 8
print("Paredes:", round(U*A*dT), "W")

# --- RESULTADO ESPERADO ---
# Estimación gruesa: 12000 BTU/h
# Calor interno: 830 W = 2832 BTU/h
# Paredes: 648 W
