# R y RStudio · R2 · Condicionales, bucles y funciones
#
# EXPLICADO FÁCIL:
# Las mismas ideas de toda la programación: decidir, repetir y crear tus propias
# recetas. En R además existe sapply, que aplica una función a cada elemento sin
# escribir el bucle.
#
# FÓRMULAS / SINTAXIS:
#   if / else
#   ifelse(c, a, b)
#   for (x in v)
#   function(x) { … }
#   sapply(v, f)

nota <- 15
if (nota >= 14) print("Aprobado") else print("Reprobado")
notas <- c(10, 15, 18)
ifelse(notas >= 14, "Aprobado", "Reprobado")
cuadrado <- function(x) x^2
sapply(1:4, cuadrado)
for (i in 1:3) cat("Vuelta", i, "\n")

# --- RESULTADO ESPERADO ---
# [1] "Aprobado"
# [1] "Reprobado" "Aprobado"  "Aprobado"
# [1]  1  4  9 16
# Vuelta 1
# Vuelta 2
# Vuelta 3
