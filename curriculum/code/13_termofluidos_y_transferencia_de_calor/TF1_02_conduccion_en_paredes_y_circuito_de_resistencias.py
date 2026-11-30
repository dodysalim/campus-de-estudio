# Termofluidos y Transferencia de Calor · TF1 · Conducción en paredes y circuito de resistencias
#
# EXPLICADO FÁCIL:
# Una pared con ladrillo, aislante y yeso es como cables en serie: cada capa frena el
# calor. Sumas las 'resistencias'.
#
# FÓRMULAS / SINTAXIS:
#   R_cond = L/(kA)
#   R_conv = 1/(hA)
#   q = ΔT/ΣR
#   U = 1/(R_tot A)
#   R_cil = ln(r₂/r₁)/(2πkL)

A = 10.0
capas = [("convección interior",1/(8*A)),("yeso 2 cm",0.02/(0.5*A)),("ladrillo 15 cm",0.15/(0.7*A)),("aislante 5 cm",0.05/(0.04*A)),("convección exterior",1/(25*A))]
R = sum(r for _,r in capas)
for n,r in capas: print(f"{n:20s} R = {r:.4f} K/W")
q = (22-2)/R
print(f"R total = {R:.4f} K/W  →  pérdida = {q:.1f} W  U = {1/(R*A):.2f} W/m²K")

# --- RESULTADO ESPERADO ---
# convección interior  R = 0.0125 K/W
# yeso 2 cm            R = 0.0040 K/W
# ladrillo 15 cm       R = 0.0214 K/W
# aislante 5 cm        R = 0.1250 K/W
# convección exterior  R = 0.0040 K/W
# R total = 0.1669 K/W  →  pérdida = 119.8 W  U = 0.60 W/m²K
