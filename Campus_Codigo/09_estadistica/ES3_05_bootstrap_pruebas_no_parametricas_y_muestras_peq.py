# Estadística · ES3 · Bootstrap, pruebas no paramétricas y muestras pequeñas
#
# EXPLICADO FÁCIL:
# Si no conoces la distribución de tus datos, puedes 'remuestrearlos' miles de veces
# para ver cuánto varía lo que calculas.
#
# FÓRMULAS / SINTAXIS:
#   bootstrap
#   intervalo percentil
#   prueba de permutación
#   Mann–Whitney
#   Wilcoxon
#   Spearman

import numpy as np
rng = np.random.default_rng(0)
x = np.array([12,15,9,30,14,11,13,45,10,16])
med = [np.median(rng.choice(x, len(x))) for _ in range(5000)]
print("mediana:", np.median(x), " IC bootstrap 95 %:", np.percentile(med,[2.5,97.5]))
from scipy import stats
print("Mann–Whitney p =", round(stats.mannwhitneyu([1,2,3,4,5],[3,4,5,6,9]).pvalue,3))

# --- RESULTADO ESPERADO ---
# mediana: 13.5  IC bootstrap 95 %: [11.  22.5]
# Mann–Whitney p = 0.114
