# Fundamentos de Ciencia de Datos · CD2 · Visualización básica: elegir el gráfico correcto
#
# EXPLICADO FÁCIL:
# Cada pregunta tiene su gráfico: comparar (barras), ver evolución (líneas), ver cómo
# se reparten los datos (histograma), ver relación (puntos).
#
# FÓRMULAS / SINTAXIS:
#   barras → comparar
#   líneas → tendencia
#   histograma → distribución
#   dispersión → relación
#   boxplot → atípicos

import numpy as np
rng = np.random.default_rng(1)
edades = rng.normal(35, 8, 1000)
conteos, bordes = np.histogram(edades, bins=6)
for c, b in zip(conteos, bordes):
    print(f"{b:5.1f}  " + "█" * (c // 20))

# --- RESULTADO ESPERADO ---
#   6.6
#  16.3  ██████
#  26.1  █████████████████████
#  35.8  ██████████████████
#  45.5  ███
#  55.3
