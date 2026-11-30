# Electricidad · EL5 · Cálculo de cargas, sección de conductores y caída de tensión
#
# EXPLICADO FÁCIL:
# Para elegir un cable no basta con que aguante la corriente: también debe llegar casi
# la misma tensión al final.
#
# FÓRMULAS / SINTAXIS:
#   ΔV = 2ρLI/S (1φ)
#   ΔV = √3ρLIcosφ/S (3φ)
#   %ΔV = ΔV/V·100

rho = 0.0175
L, I, V = 40, 16, 120
for S in (2.5, 4, 6):
    dV = 2*rho*L*I/S
    print(f"S = {S} mm²: caída = {dV:.2f} V ({dV/V*100:.1f} %)")

# --- RESULTADO ESPERADO ---
# S = 2.5 mm²: caída = 8.96 V (7.5 %)
# S = 4 mm²: caída = 5.60 V (4.7 %)
# S = 6 mm²: caída = 3.73 V (3.1 %)
