# Investigación de Operaciones · IO3 · Simulación Monte Carlo
#
# EXPLICADO FÁCIL:
# Si un cálculo exacto es difícil, repites el experimento miles de veces con números
# aleatorios y observas el resultado promedio.
#
# FÓRMULAS / SINTAXIS:
#   muestreo
#   réplicas
#   intervalo de confianza
#   error ∝ 1/√n

import numpy as np
rng = np.random.default_rng(42)
n = 100000
# duración de un proyecto con 3 tareas en serie (triangular)
t = sum(rng.triangular(a,m,b,n) for a,m,b in [(4,6,10),(2,3,6),(5,8,14)])
print("duración media:", round(float(t.mean()),2), " P(>20 días):", round(float((t>20).mean()),3), " percentil 90:", round(float(np.percentile(t,90)),2))

# --- RESULTADO ESPERADO ---
# duración media: 19.34  P(>20 días): 0.382  percentil 90: 22.54
