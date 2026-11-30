# Termofluidos y Transferencia de Calor · TF2 · Convección natural
#
# EXPLICADO FÁCIL:
# El aire junto a una estufa se calienta, pesa menos y sube; el aire frío baja a
# ocupar su lugar. Ese movimiento espontáneo es la convección natural.
#
# FÓRMULAS / SINTAXIS:
#   Gr = gβΔT L³/ν²
#   Ra = Gr·Pr
#   β = 1/T (gas ideal)
#   Churchill–Chu

g, T_s, T_inf = 9.81, 80.0+273.15, 20.0+273.15
Tf = (T_s+T_inf)/2; beta = 1/Tf
nu, alpha, k, Pr, L = 1.9e-5, 2.7e-5, 0.028, 0.71, 0.5     # aire a ~320 K
Ra = g*beta*(T_s-T_inf)*L**3/(nu*alpha)
Nu = (0.825 + 0.387*Ra**(1/6)/(1+(0.492/Pr)**(9/16))**(8/27))**2
h = Nu*k/L
print(f"Ra = {Ra:.2e}  Nu = {Nu:.1f}  h = {h:.2f} W/m²K")

# --- RESULTADO ESPERADO ---
# Ra = 4.44e+08  Nu = 95.7  h = 5.36 W/m²K
