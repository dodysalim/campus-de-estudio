# Termofluidos y Transferencia de Calor · TF2 · Convección forzada: Re, Pr y Nu
#
# EXPLICADO FÁCIL:
# Soplar sobre un café caliente lo enfría más rápido: el aire en movimiento se lleva
# el calor. Cuánto, depende de tres números sin dimensiones.
#
# FÓRMULAS / SINTAXIS:
#   Nu = hL/k
#   Pr = μcp/k
#   Dittus–Boelter: Nu = 0,023 Re^0,8 Pr^0,4
#   laminar en tubo: Nu = 3,66

rho, mu, cp, k = 998, 1.0e-3, 4180, 0.6        # agua
D, v = 0.025, 1.5
Re = rho*v*D/mu; Pr = mu*cp/k
Nu = 0.023*Re**0.8*Pr**0.4
h = Nu*k/D
print(f"Re = {Re:.0f}  Pr = {Pr:.2f}  Nu = {Nu:.1f}  h = {h:.0f} W/m²K")

# --- RESULTADO ESPERADO ---
# Re = 37425  Pr = 6.97  Nu = 227.8  h = 5466 W/m²K
