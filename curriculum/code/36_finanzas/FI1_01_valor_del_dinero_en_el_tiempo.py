# Finanzas · FI1 · Valor del dinero en el tiempo
#
# EXPLICADO FÁCIL:
# Un dólar hoy vale más que un dólar mañana, porque hoy lo puedes invertir y ganar
# interés. Por eso comparamos dinero siempre en la misma fecha.
#
# FÓRMULAS / SINTAXIS:
#   VF = VP(1+i)^n
#   VP = VF/(1+i)^n
#   TEA = (1+j/m)^m − 1
#   regla del 72

VP, i, n = 1000, 0.08, 10
VF = VP*(1+i)**n
print("VF compuesto:", round(VF,2), " VF simple:", VP*(1+i*n))
print("VP de 5000 dentro de 5 años al 6 %:", round(5000/1.06**5,2))
j, m = 0.12, 12
print("TEA de 12 % nominal mensual:", round((1+j/m)**m-1,5))
print("años para duplicar al 8 %:", round(72/8,1), "(regla) vs", round(__import__("math").log(2)/__import__("math").log(1.08),2), "(exacto)")

# --- RESULTADO ESPERADO ---
# VF compuesto: 2158.92  VF simple: 1800.0
# VP de 5000 dentro de 5 años al 6 %: 3736.29
# TEA de 12 % nominal mensual: 0.12683
# años para duplicar al 8 %: 9.0 (regla) vs 9.01 (exacto)
