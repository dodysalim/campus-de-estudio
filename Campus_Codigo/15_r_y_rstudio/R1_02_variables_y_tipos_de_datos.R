# R y RStudio · R1 · Variables y tipos de datos
#
# EXPLICADO FÁCIL:
# En R guardas cosas con una flechita: x <- 5 significa 'mete el 5 en la caja x'. Cada
# caja tiene un tipo: número, texto o verdadero/falso.
#
# FÓRMULAS / SINTAXIS:
#   x <- 5
#   class(x)
#   as.numeric("3")
#   is.na(x)
#   TRUE / FALSE
#   NA

x <- 5
nombre <- "Ana"
activo <- TRUE
class(x)
class(nombre)
class(activo)
as.numeric("12") + 3
is.na(NA)

# --- RESULTADO ESPERADO ---
# [1] "numeric"
# [1] "character"
# [1] "logical"
# [1] 15
# [1] TRUE
