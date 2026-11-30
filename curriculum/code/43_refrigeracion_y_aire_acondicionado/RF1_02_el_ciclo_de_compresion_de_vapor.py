# Refrigeración y Aire Acondicionado · RF1 · El ciclo de compresión de vapor
#
# EXPLICADO FÁCIL:
# El refrigerante recorre un circuito cerrado: en el evaporador hierve y absorbe
# calor; en el condensador se vuelve líquido y lo suelta afuera.
#
# FÓRMULAS / SINTAXIS:
#   COP = Q_e/W
#   COP(Carnot) = Te/(Tc − Te)
#   Q_e = ṁ·(h1 − h4)

Te, Tc = -10 + 273.15, 40 + 273.15
cop_carnot = Te/(Tc-Te)
print("COP máximo teórico:", round(cop_carnot,2))
Qe, W = 3.5, 1.2     # kW
print("COP real:", round(Qe/W,2))
print("Calor expulsado en el condensador:", Qe+W, "kW")

# --- RESULTADO ESPERADO ---
# COP máximo teórico: 5.26
# COP real: 2.92
# Calor expulsado en el condensador: 4.7 kW
