# Termofluidos y Transferencia de Calor · TF1 · Los tres modos de transferir calor
#
# EXPLICADO FÁCIL:
# El calor viaja de tres maneras: por contacto (la cuchara caliente en la sopa),
# moviéndose con el fluido (el aire caliente sube) y por radiación (el calor del sol
# que sientes en la cara).
#
# FÓRMULAS / SINTAXIS:
#   Fourier: q = −kA dT/dx
#   Newton: q = hA(T_s − T_∞)
#   Radiación: q = εσA(T_s⁴ − T_alr⁴)
#   σ = 5,67×10⁻⁸ W/m²K⁴

k_cobre, k_acero, k_vidrio, k_aire = 400, 45, 1.0, 0.026
A, dT, L = 1.0, 20.0, 0.1
for n,k in [("cobre",k_cobre),("acero",k_acero),("vidrio",k_vidrio),("aire",k_aire)]:
    print(f"{n:6s} q = {k*A*dT/L:9.1f} W (pared de 10 cm, ΔT = 20 K)")

# --- RESULTADO ESPERADO ---
# cobre  q =   80000.0 W (pared de 10 cm, ΔT = 20 K)
# acero  q =    9000.0 W (pared de 10 cm, ΔT = 20 K)
# vidrio q =     200.0 W (pared de 10 cm, ΔT = 20 K)
# aire   q =       5.2 W (pared de 10 cm, ΔT = 20 K)
