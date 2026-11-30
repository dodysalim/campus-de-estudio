# R y RStudio · R3 · Estadística descriptiva
#
# EXPLICADO FÁCIL:
# Describir los datos es resumirlos en pocos números: cuál es el valor típico (media o
# mediana) y cuánto se separan los datos entre sí (desviación estándar).
#
# FÓRMULAS / SINTAXIS:
#   mean
#   median
#   sd
#   var
#   quantile(x, 0.9)
#   summary(x)
#   table(x)
#   na.rm = TRUE

x <- c(4, 8, 15, 16, 23, 42)
mean(x)
median(x)
sd(x)
quantile(x, 0.9)
summary(x)

# --- RESULTADO ESPERADO ---
# [1] 18
# [1] 15.5
# [1] 13.49074
#  90%
# 32.5
#    Min. 1st Qu.  Median    Mean 3rd Qu.    Max.
#    4.00    9.75   15.50   18.00   21.25   42.00
