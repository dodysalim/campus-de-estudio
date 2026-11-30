# Termodinámica · TD2 · Refrigeración y bombas de calor
#
# EXPLICADO FÁCIL:
# Tu nevera no 'crea frío': saca calor de adentro y lo tira afuera con ayuda de un
# compresor, como una bomba de agua que sube calor.
#
# FÓRMULAS / SINTAXIS:
#   COP_R = (h₁ − h₄)/(h₂ − h₁)
#   COP_BC = COP_R + 1
#   1 TR = 3,517 kW

h1, h2, h3 = 395.0, 430.0, 250.0    # kJ/kg (R-134a, valores típicos)
h4 = h3                              # válvula: h cte
qL, w, qH = h1-h4, h2-h1, h2-h3
print("COP refrigeración:", round(qL/w,2), "  COP bomba de calor:", round(qH/w,2))
print("capacidad 3 TR =", round(3*3.517,2), "kW  → caudal de refrigerante:", round(3*3.517/qL,3), "kg/s")

# --- RESULTADO ESPERADO ---
# COP refrigeración: 4.14   COP bomba de calor: 5.14
# capacidad 3 TR = 10.55 kW  → caudal de refrigerante: 0.073 kg/s
