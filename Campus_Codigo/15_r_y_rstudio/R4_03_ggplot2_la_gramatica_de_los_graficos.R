# R y RStudio · R4 · ggplot2: la gramática de los gráficos
#
# EXPLICADO FÁCIL:
# ggplot2 dibuja gráficos por capas, como armar un collage: primero el lienzo con los
# datos, luego los puntos o barras, y al final títulos y colores.
#
# FÓRMULAS / SINTAXIS:
#   ggplot(datos, aes(x, y)) + geom_point() + labs(title = ...) + facet_wrap(~grupo) + theme_minimal() + ggsave()

library(ggplot2)
ggplot(mtcars, aes(x = wt, y = mpg, color = factor(cyl))) +
  geom_point(size = 3) +
  geom_smooth(method = "lm", se = FALSE) +
  labs(title = "Peso vs consumo", x = "Peso (1000 lb)", y = "Millas por galón", color = "Cilindros") +
  theme_minimal()

# --- RESULTADO ESPERADO ---
# (se muestra un diagrama de dispersión con tres líneas de tendencia, una por número de cilindros: a mayor peso, menor rendimiento)
