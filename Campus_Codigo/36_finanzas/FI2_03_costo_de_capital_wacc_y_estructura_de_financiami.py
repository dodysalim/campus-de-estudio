# Finanzas · FI2 · Costo de capital (WACC) y estructura de financiamiento
#
# EXPLICADO FÁCIL:
# Una empresa se financia con deuda y con dinero de sus dueños; cada fuente cuesta
# distinto. El WACC es el promedio de esos costos.
#
# FÓRMULAS / SINTAXIS:
#   WACC = E/V·Ke + D/V·Kd(1−t)
#   escudo fiscal
#   apalancamiento

E, D = 600, 400
Ke, Kd, t = 0.14, 0.09, 0.25
V = E+D
wacc = E/V*Ke + D/V*Kd*(1-t)
print("WACC:", round(wacc,4))
for ROA in (0.06, 0.12):
    roe = ROA + (ROA-Kd)*(1-t)*D/E
    print(f"ROA {ROA:.0%} → ROE {roe:.2%}")

# --- RESULTADO ESPERADO ---
# WACC: 0.111
# ROA 6% → ROE 4.50%
# ROA 12% → ROE 13.50%
