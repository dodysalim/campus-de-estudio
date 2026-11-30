# Soldadura · SO4 · Aporte de calor
#
# EXPLICADO FÁCIL:
# El calor que entra a la pieza decide cómo queda el metal: poco calor deja falta de
# fusión; demasiado quema, deforma y debilita.
#
# FÓRMULAS / SINTAXIS:
#   HI = V·I·60/(1000·v) [kJ/mm]
#   HI_neto = η·HI

V, I, v = 24, 200, 300
HI = V*I*60/(1000*v)
print("HI =", round(HI,2), "kJ/mm")
eta = 0.8
print("HI neto (η =", eta, "):", round(eta*HI,2), "kJ/mm")
v2 = 150
print("Si avanzas a la mitad de velocidad:", round(V*I*60/(1000*v2),2), "kJ/mm")

# --- RESULTADO ESPERADO ---
# HI = 0.96 kJ/mm
# HI neto (η = 0.8 ): 0.77 kJ/mm
# Si avanzas a la mitad de velocidad: 1.92 kJ/mm
