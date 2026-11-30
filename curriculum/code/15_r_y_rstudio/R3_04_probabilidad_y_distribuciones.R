# R y RStudio · R3 · Probabilidad y distribuciones
#
# EXPLICADO FÁCIL:
# R tiene todas las distribuciones de la probabilidad listas: cada una con cuatro
# funciones que empiezan con d, p, q y r: densidad, probabilidad acumulada, cuantil y
# valores al azar.
#
# FÓRMULAS / SINTAXIS:
#   dnorm
#   pnorm(q)
#   qnorm(p)
#   rnorm(n, media, sd)
#   dbinom(x, n, p)
#   set.seed(123)

pnorm(1.96)
qnorm(0.975)
dbinom(3, size = 10, prob = 0.5)
pbinom(3, 10, 0.5)
set.seed(123)
length(rnorm(100, mean = 50, sd = 10))

# --- RESULTADO ESPERADO ---
# [1] 0.9750021
# [1] 1.959964
# [1] 0.1171875
# [1] 0.171875
# [1] 100
