# Soldadura · SO3 · Resistencia de una soldadura de filete
#
# EXPLICADO FÁCIL:
# Un filete trabaja por su garganta, que es más pequeña que el cateto. Por eso hace
# falta calcular, no adivinar.
#
# FÓRMULAS / SINTAXIS:
#   a = 0,707·w
#   φRn = 0,75·0,6·F_EXX·a (por unidad de longitud)

w = 6          # mm, cateto
FEXX = 482     # MPa (E70)
a = 0.707*w
phiRn = 0.75*0.60*FEXX*a     # N/mm
print("Garganta efectiva:", round(a,2), "mm")
print("Resistencia de diseño por mm de cordón:", round(phiRn), "N/mm")
L = 100        # mm de cordón
print("Capacidad de", L, "mm de cordón:", round(phiRn*L/1000,1), "kN")

# --- RESULTADO ESPERADO ---
# Garganta efectiva: 4.24 mm
# Resistencia de diseño por mm de cordón: 920 N/mm
# Capacidad de 100 mm de cordón: 92.0 kN
