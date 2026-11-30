# Ciencia de Datos · 13 · Visualización con Matplotlib y Seaborn
#
# EXPLICADO FÁCIL:
# Elegir un gráfico es elegir la herramienta para el mensaje: barras para comparar,
# líneas para ver cómo algo cambia en el tiempo, histograma para ver cómo se reparten
# los datos, dispersión para ver si dos cosas se relacionan. Un buen gráfico se
# entiende en 5 segundos.
#
# FÓRMULAS / SINTAXIS:
#   plt.plot()
#   plt.bar()
#   plt.hist()
#   plt.scatter()
#   sns.boxplot()
#   sns.heatmap()

import seaborn as sns
sns.scatterplot(data=df, x="horas", y="nota")
