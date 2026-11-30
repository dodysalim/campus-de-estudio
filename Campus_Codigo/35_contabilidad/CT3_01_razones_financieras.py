# Contabilidad · CT3 · Razones financieras
#
# EXPLICADO FÁCIL:
# Los estados financieros dicen mucho, pero comparar números con números (razones)
# revela salud, eficiencia y riesgo, igual que los signos vitales de una persona.
#
# FÓRMULAS / SINTAXIS:
#   razón corriente = AC/PC
#   ROE = UN/Patrimonio
#   ROA = UN/Activo
#   DuPont: ROE = margen × rotación × apalancamiento

AC, PC, inv, activo, patrim, ventas, UN = 60000, 30000, 20000, 150000, 70000, 200000, 18000
print("razón corriente:", AC/PC, " prueba ácida:", (AC-inv)/PC)
print("endeudamiento:", round((activo-patrim)/activo,3), " ROA:", UN/activo, " ROE:", round(UN/patrim,3))
m, r, a = UN/ventas, ventas/activo, activo/patrim
print("DuPont:", round(m,3), "×", round(r,3), "×", round(a,3), "=", round(m*r*a,3))

# --- RESULTADO ESPERADO ---
# razón corriente: 2.0  prueba ácida: 1.3333333333333333
# endeudamiento: 0.533  ROA: 0.12  ROE: 0.257
# DuPont: 0.09 × 1.333 × 2.143 = 0.257
