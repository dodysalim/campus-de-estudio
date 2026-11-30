# R y RStudio · R2 · Filtrar, ordenar y resumir con R base
#
# EXPLICADO FÁCIL:
# Con unas pocas instrucciones decides quiénes entran en tu análisis (filtrar), en qué
# orden los miras (ordenar) y cuánto suman por grupo (resumir). Es como preguntar a la
# tabla.
#
# FÓRMULAS / SINTAXIS:
#   df[df$edad > 30, ]
#   subset(df, edad > 30)
#   df[order(df$edad), ]
#   aggregate(y ~ g, df, sum)
#   table(x)

clientes <- data.frame(
  nombre = c("Ana", "Luis", "María", "Pedro"),
  ciudad = c("Guayaquil", "Quito", "Guayaquil", "Cuenca"),
  edad = c(28, 35, 41, 22)
)
subset(clientes, edad > 30)
clientes[order(clientes$edad, decreasing = TRUE), ]
aggregate(edad ~ ciudad, data = clientes, FUN = mean)

# --- RESULTADO ESPERADO ---
#   nombre    ciudad edad
# 2   Luis     Quito   35
# 3  María Guayaquil   41
#   nombre    ciudad edad
# 3  María Guayaquil   41
# 2   Luis     Quito   35
# 1    Ana Guayaquil   28
# 4  Pedro    Cuenca   22
#      ciudad edad
# 1    Cuenca 22.0
# 2 Guayaquil 34.5
# 3     Quito 35.0
