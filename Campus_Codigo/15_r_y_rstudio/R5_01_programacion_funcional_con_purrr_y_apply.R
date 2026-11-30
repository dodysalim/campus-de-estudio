# R y RStudio · R5 · Programación funcional con purrr y apply
#
# EXPLICADO FÁCIL:
# En vez de repetir una operación con un bucle, le das a R la receta y la lista de
# ingredientes, y ella la aplica a todos. Es más corto y menos propenso a errores.
#
# FÓRMULAS / SINTAXIS:
#   lapply
#   sapply
#   vapply
#   purrr::map
#   map_dbl
#   reduce
#   safely
#   closures

library(purrr)
cuadrados <- map_dbl(1:5, \(x) x^2)
cuadrados
suma_acum <- reduce(1:5, `+`, .accumulate = TRUE)
suma_acum
segura <- possibly(\(x) log(x), otherwise = NA)
map_dbl(list(10, "a", 100), segura)

# --- RESULTADO ESPERADO ---
# [1]  1  4  9 16 25
# [1]  1  3  6 10 15
# [1] 2.302585       NA 4.605170
