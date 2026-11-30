# R y RStudio · R5 · Rendimiento: vectorizar, data.table y paralelismo
#
# EXPLICADO FÁCIL:
# Para que R vuele: no hagas cosas fila por fila si puedes hacerlas por columna
# entera; usa herramientas diseñadas para tablas enormes y reparte el trabajo entre
# varios núcleos.
#
# FÓRMULAS / SINTAXIS:
#   system.time
#   profvis
#   bench
#   data.table
#   :=
#   arrow
#   duckdb
#   future
#   Rcpp

library(data.table)
DT <- data.table(g = rep(c("a","b"), each = 3), x = 1:6)
DT[, .(suma = sum(x), media = mean(x)), by = g]
DT[x > 2, y := x * 10]
DT

# --- RESULTADO ESPERADO ---
#    g suma media
# 1: a    6     2
# 2: b   15     5
#    g x   y
# 1: a 1  NA
# 2: a 2  NA
# 3: a 3  30
# 4: b 4  40
# 5: b 5  50
# 6: b 6  60
