# Mecánica de Fluidos · MF1 · Qué es un fluido y sus propiedades
#
# EXPLICADO FÁCIL:
# Un fluido es lo que se adapta a la forma de su recipiente: agua, aceite, aire. Un
# sólido se resiste a deformarse; un fluido fluye.
#
# FÓRMULAS / SINTAXIS:
#   ρ = m/V
#   γ = ρg
#   SG = ρ/ρ_agua
#   ν = μ/ρ
#   τ = μ(du/dy)

rho_agua, g = 1000, 9.81
m, V = 850, 1.0           # kg, m³ de un aceite
rho = m/V
print("densidad:", rho, "kg/m³  SG =", rho/rho_agua)
print("peso específico:", round(rho*g), "N/m³")
mu, du, dy = 0.1, 2.0, 0.005   # Pa·s, m/s, m
print("esfuerzo cortante:", mu*du/dy, "Pa")

# --- RESULTADO ESPERADO ---
# densidad: 850.0 kg/m³  SG = 0.85
# peso específico: 8338 N/m³
# esfuerzo cortante: 40.0 Pa
