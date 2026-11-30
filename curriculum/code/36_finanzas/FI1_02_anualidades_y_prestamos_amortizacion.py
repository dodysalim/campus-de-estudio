# Finanzas · FI1 · Anualidades y préstamos (amortización)
#
# EXPLICADO FÁCIL:
# Cuando pagas un préstamo en cuotas iguales, al principio pagas más interés y al
# final más capital.
#
# FÓRMULAS / SINTAXIS:
#   Cuota = P·i/(1−(1+i)^−n)
#   interés = saldo·i
#   perpetuidad = C/i

P, tasa_anual, n = 10000, 0.12, 12
i = tasa_anual/12
cuota = P*i/(1-(1+i)**-n)
print("cuota mensual:", round(cuota,2))
saldo = P
for k in range(1,4):
    inte = saldo*i; cap = cuota-inte; saldo -= cap
    print(f"mes {k}: interés {inte:.2f}  capital {cap:.2f}  saldo {saldo:.2f}")
print("total pagado:", round(cuota*n,2), " intereses:", round(cuota*n-P,2))

# --- RESULTADO ESPERADO ---
# cuota mensual: 888.49
# mes 1: interés 100.00  capital 788.49  saldo 9211.51
# mes 2: interés 92.12  capital 796.37  saldo 8415.14
# mes 3: interés 84.15  capital 804.34  saldo 7610.80
# total pagado: 10661.85  intereses: 661.85
