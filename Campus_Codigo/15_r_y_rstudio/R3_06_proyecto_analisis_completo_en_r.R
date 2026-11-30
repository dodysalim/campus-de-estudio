# R y RStudio · R3 · Proyecto: análisis completo en R
#
# EXPLICADO FÁCIL:
# Un análisis completo sigue una receta de cinco pasos: importar, limpiar, explorar,
# modelar y comunicar. En un proyecto de RStudio y un documento R Markdown puedes
# mezclar código, resultados y texto en un solo informe.
#
# FÓRMULAS / SINTAXIS:
#   importar → limpiar → explorar → modelar → comunicar
#   R Markdown / Quarto
#   Shiny
#   proyecto de RStudio

library(dplyr)
ventas <- data.frame(
  mes = c("Ene", "Ene", "Feb", "Feb", "Mar"),
  unidades = c(10, 5, 12, NA, 20),
  precio = c(3, 8, 3, 8, 3)
)
ventas <- ventas %>%
  mutate(unidades = ifelse(is.na(unidades), 0, unidades),
         total = unidades * precio)
ventas %>% group_by(mes) %>% summarise(total = sum(total))
sum(ventas$total)

# --- RESULTADO ESPERADO ---
# # A tibble: 3 × 2
#   mes   total
#   <chr> <dbl>
# 1 Ene      70
# 2 Feb      36
# 3 Mar      60
# [1] 166
