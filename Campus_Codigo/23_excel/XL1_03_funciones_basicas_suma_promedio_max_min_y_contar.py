# Excel · XL1 · Funciones básicas: SUMA, PROMEDIO, MAX, MIN y CONTAR
#
# EXPLICADO FÁCIL:
# Las funciones son atajos: en vez de sumar celda por celda, dices «suma de este
# rango».
#
# FÓRMULAS / SINTAXIS:
#   =SUMA(B2:B6)
#   =PROMEDIO()
#   =MAX()
#   =MIN()
#   =CONTAR()
#   =REDONDEAR(x;n)

import statistics as st
ventas = [120, 80, 150, 95, 200]
print("=SUMA(B2:B6)       →", sum(ventas))
print("=PROMEDIO(B2:B6)   →", sum(ventas)/len(ventas))
print("=MAX / =MIN        →", max(ventas), "/", min(ventas))
print("=MEDIANA(B2:B6)    →", st.median(ventas))
print("=REDONDEAR(PROMEDIO(B2:B6);0) →", round(sum(ventas)/len(ventas)))

# --- RESULTADO ESPERADO ---
# =SUMA(B2:B6)       → 645
# =PROMEDIO(B2:B6)   → 129.0
# =MAX / =MIN        → 200 / 80
# =MEDIANA(B2:B6)    → 120
# =REDONDEAR(PROMEDIO(B2:B6);0) → 129
