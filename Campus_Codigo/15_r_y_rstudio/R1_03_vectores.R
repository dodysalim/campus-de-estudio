# R y RStudio · R1 · Vectores
#
# EXPLICADO FÁCIL:
# Un vector es una fila de valores del mismo tipo, como una fila de casilleros con
# notas. En R todo es un vector, incluso un número solo. La gran ventaja: una
# operación se aplica a toda la fila a la vez.
#
# FÓRMULAS / SINTAXIS:
#   c(1, 2, 3)
#   v[2]
#   v[v > 10]
#   seq(1, 10, by = 3)
#   rep(x, times)
#   mean(v)
#   sd(v)

v <- c(4, 8, 15, 16, 23, 42)
length(v)
v[2]
v * 2
v[v > 15]
mean(v)
median(v)
seq(1, 10, by = 3)

# --- RESULTADO ESPERADO ---
# [1] 6
# [1] 8
# [1]  8 16 30 32 46 84
# [1] 16 23 42
# [1] 18
# [1] 15.5
# [1]  1  4  7 10
