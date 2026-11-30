# Economía · EC3 · Modelos macro: Keynes, IS–LM y política fiscal/monetaria
#
# EXPLICADO FÁCIL:
# Si la gente gasta menos, las empresas venden menos, despiden y se gasta aún menos.
# El Estado puede intervenir para romper el círculo.
#
# FÓRMULAS / SINTAXIS:
#   multiplicador = 1/(1−c)
#   Y = C + I + G
#   IS–LM
#   Phillips

c0, c, I, G = 100, 0.8, 200, 300
Y = (c0 + I + G)/(1-c)
print("ingreso de equilibrio:", round(Y,1), " multiplicador:", round(1/(1-c),2))
Y2 = (c0 + I + G + 50)/(1-c)
print("si G sube 50 → Y =", round(Y2,1), " (cambio", round(Y2-Y,1), ")")

# --- RESULTADO ESPERADO ---
# ingreso de equilibrio: 3000.0  multiplicador: 5.0
# si G sube 50 → Y = 3250.0  (cambio 250.0 )
