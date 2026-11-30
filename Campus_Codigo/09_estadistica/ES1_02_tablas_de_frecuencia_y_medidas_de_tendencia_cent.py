# Estadística · ES1 · Tablas de frecuencia y medidas de tendencia central
#
# EXPLICADO FÁCIL:
# Una tabla de frecuencias cuenta cuántas veces ocurre cada valor. La media, la
# mediana y la moda son tres formas de decir 'lo típico'.
#
# FÓRMULAS / SINTAXIS:
#   x̄ = Σx/n
#   media ponderada
#   mediana
#   moda
#   media geométrica = (Πx)^(1/n)

import numpy as np, collections
datos = [4,5,5,6,7,7,7,9,10,40]
print("frecuencias:", dict(collections.Counter(datos)))
print("media:", np.mean(datos), " mediana:", np.median(datos), " moda:", collections.Counter(datos).most_common(1)[0][0])
crec = [1.10, 1.05, 1.20]
print("crecimiento medio (geométrica):", round(np.prod(crec)**(1/3),4))

# --- RESULTADO ESPERADO ---
# frecuencias: {4: 1, 5: 2, 6: 1, 7: 3, 9: 1, 10: 1, 40: 1}
# media: 10.0  mediana: 7.0  moda: 7
# crecimiento medio (geométrica): 1.1149
