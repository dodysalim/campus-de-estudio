# Fundamentos de Ciencia de Datos · CD2 · Medidas de resumen: media, mediana y moda
#
# EXPLICADO FÁCIL:
# Si en un bus viajan 9 estudiantes con 1 dólar y un millonario con 1 000 000, el
# 'promedio' dirá que todos son ricos. La mediana cuenta la historia real.
#
# FÓRMULAS / SINTAXIS:
#   media = Σx / n
#   mediana
#   moda
#   s = √(Σ(x−x̄)²/(n−1))
#   IQR = Q3 − Q1

import numpy as np
sueldos = np.array([400,420,450,430,410,440,5000])
print("media:", round(sueldos.mean(),1))
print("mediana:", np.median(sueldos))
print("desv. estándar:", round(sueldos.std(ddof=1),1))
q1,q3 = np.percentile(sueldos,[25,75])
print("IQR:", q3-q1)

# --- RESULTADO ESPERADO ---
# media: 1078.6
# mediana: 430.0
# desv. estándar: 1729.3
# IQR: 30.0
