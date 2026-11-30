# Termofluidos y Transferencia de Calor · TF2 · Radiación térmica
#
# EXPLICADO FÁCIL:
# Un fogón calienta tus manos aunque haya aire frío en medio: el calor viaja como luz
# infrarroja. Todo cuerpo con temperatura emite radiación.
#
# FÓRMULAS / SINTAXIS:
#   E = εσT⁴
#   q = εσA(T_s⁴ − T_alr⁴)
#   Wien: λ_máx = 2898/T [μm]
#   R = (1−ε)/(εA)

sigma = 5.67e-8
eps, A = 0.85, 2.0
Ts, Talr = 400.0, 300.0      # K
q = eps*sigma*A*(Ts**4 - Talr**4)
print(f"calor radiado neto: {q:.1f} W")
for T in (300, 1000, 5800):
    print(f"T = {T} K → λ máx = {2898/T:.2f} μm")

# --- RESULTADO ESPERADO ---
# calor radiado neto: 1686.8 W
# T = 300 K → λ máx = 9.66 μm
# T = 1000 K → λ máx = 2.90 μm
# T = 5800 K → λ máx = 0.50 μm
