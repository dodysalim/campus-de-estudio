# R y RStudio · R4 · dplyr: el idioma de la manipulación de datos
#
# EXPLICADO FÁCIL:
# dplyr es una cadena de montaje para tablas: filtras las filas que sirven, eliges
# columnas, creas columnas nuevas, agrupas y resumes. El símbolo |> (pipe) significa
# 'y luego', y hace que el código se lea como una receta.
#
# FÓRMULAS / SINTAXIS:
#   filter
#   select
#   mutate
#   arrange
#   group_by
#   summarise
#   left_join
#   case_when
#   |>

library(dplyr)
ventas <- data.frame(
  ciudad = c("Quito","Quito","Guayaquil","Cuenca"),
  producto = c("Mouse","Laptop","Laptop","Silla"),
  total = c(15, 800, 800, 60))
ventas |>
  group_by(ciudad) |>
  summarise(total = sum(total), n = n()) |>
  arrange(desc(total))

# --- RESULTADO ESPERADO ---
# # A tibble: 3 × 3
#   ciudad     total     n
#   <chr>      <dbl> <int>
# 1 Guayaquil   800     1
# 2 Quito       815     2
# 3 Cuenca       60     1
