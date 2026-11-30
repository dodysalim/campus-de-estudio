# Estadística · ES3 · ANOVA y comparaciones múltiples
#
# EXPLICADO FÁCIL:
# Para comparar tres o más grupos (tres métodos de enseñanza) no haces muchas pruebas
# t: ANOVA los compara a la vez para no inflar el error.
#
# FÓRMULAS / SINTAXIS:
#   F = CM_entre/CM_dentro
#   post hoc: Tukey / Bonferroni
#   Kruskal–Wallis
#   1 − (1−α)^m

import numpy as np
from scipy import stats
A = [78,82,75,80,79]; B = [85,88,84,90,87]; C = [76,74,79,77,75]
F, p = stats.f_oneway(A,B,C); print(f"ANOVA: F = {F:.2f}, p = {p:.6f}")
pv = stats.tukey_hsd(A,B,C).pvalue
for i,j,n in ((0,1,"A–B"),(0,2,"A–C"),(1,2,"B–C")): print("Tukey", n, "p =", round(float(pv[i,j]),4))
print("P(≥1 falso positivo en 10 pruebas):", round(1-0.95**10,3))

# --- RESULTADO ESPERADO ---
# ANOVA: F = 28.43, p = 0.000028
# Tukey A–B p = 0.0004
# Tukey A–C p = 0.2193
# Tukey B–C p = 0.0
# P(≥1 falso positivo en 10 pruebas): 0.401
