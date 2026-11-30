# R y RStudio · R2 · Data frames
#
# EXPLICADO FÁCIL:
# Un data frame es la tabla de Excel de R: filas son casos (clientes, pedidos) y
# columnas son variables (edad, ciudad). Es la estructura central del análisis de
# datos.
#
# FÓRMULAS / SINTAXIS:
#   data.frame(a = …, b = …)
#   df$col
#   df[1, 2]
#   head(df)
#   nrow(df)
#   summary(df)
#   df$nueva <- …

clientes <- data.frame(
  nombre = c("Ana", "Luis", "María", "Pedro"),
  ciudad = c("Guayaquil", "Quito", "Guayaquil", "Cuenca"),
  edad = c(28, 35, 41, 22)
)
clientes
nrow(clientes)
mean(clientes$edad)
clientes$mayor <- clientes$edad >= 30
clientes

# --- RESULTADO ESPERADO ---
#   nombre    ciudad edad
# 1    Ana Guayaquil   28
# 2   Luis     Quito   35
# 3  María Guayaquil   41
# 4  Pedro    Cuenca   22
# [1] 4
# [1] 31.5
#   nombre    ciudad edad mayor
# 1    Ana Guayaquil   28 FALSE
# 2   Luis     Quito   35  TRUE
# 3  María Guayaquil   41  TRUE
# 4  Pedro    Cuenca   22 FALSE
