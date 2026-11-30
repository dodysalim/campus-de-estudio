# Notación Matemática · NM3 · Estadística
#
# EXPLICADO FÁCIL:
# La estadística resume muchos datos en unos pocos números: el promedio dice dónde
# está el centro y la desviación dice qué tan regados están.
#
# FÓRMULAS / SINTAXIS:
#   x̄ = Σxᵢ/n
#   s² = Σ(xᵢ − x̄)²/(n − 1)
#   z = (x − μ)/σ
#   e = y − ŷ

import statistics as st
x = [4, 8, 6, 5, 7]
print("x̄ =", st.mean(x))
print("s² =", round(st.variance(x), 2), "  s =", round(st.stdev(x), 3))
z = (8 - st.mean(x)) / st.stdev(x)
print("z del valor 8 =", round(z, 2))

# --- RESULTADO ESPERADO ---
# x̄ = 6
# s² = 2.5   s = 1.581
# z del valor 8 = 1.26
