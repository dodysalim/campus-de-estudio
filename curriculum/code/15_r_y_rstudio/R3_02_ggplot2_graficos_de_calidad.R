# R y RStudio · R3 · ggplot2: gráficos de calidad
#
# EXPLICADO FÁCIL:
# ggplot2 dibuja por capas, como una pintura: primero el lienzo con los datos, luego
# los puntos o barras, y al final los títulos y colores. Es la herramienta de gráficos
# más admirada del mundo del análisis.
#
# FÓRMULAS / SINTAXIS:
#   ggplot(df, aes(x, y)) + geom_col() + labs(title = …) + theme_minimal()
#   facet_wrap(~ var)
#   ggsave()

library(ggplot2)
ventas <- data.frame(
  ciudad = c("Guayaquil", "Quito", "Cuenca"),
  ingresos = c(830, 800, 60)
)
ggplot(ventas, aes(x = ciudad, y = ingresos, fill = ciudad)) +
  geom_col() +
  labs(title = "Ingresos por ciudad", x = "Ciudad", y = "Dólares") +
  theme_minimal()

# --- RESULTADO ESPERADO ---
# (Se muestra un gráfico de barras con tres barras de colores: Guayaquil 830, Quito 800, Cuenca 60, con el título «Ingresos por ciudad».)
