# R y RStudio · R1 · Matrices y listas
#
# EXPLICADO FÁCIL:
# Una matriz es una tabla de números del mismo tipo, como un tablero de ajedrez. Una
# lista es un cajón con compartimientos donde cada uno puede guardar cosas distintas:
# un número, un texto y hasta una tabla.
#
# FÓRMULAS / SINTAXIS:
#   matrix(1:6, nrow = 2)
#   dim(m)
#   m[1, 2]
#   t(m)
#   list(a = 1, b = "x")
#   l$a
#   l[[2]]

m <- matrix(1:6, nrow = 2)
m
dim(m)
m[2, 3]
persona <- list(nombre = "Ana", edad = 28)
persona$nombre
persona[["edad"]]

# --- RESULTADO ESPERADO ---
#      [,1] [,2] [,3]
# [1,]    1    3    5
# [2,]    2    4    6
# [1] 2 3
# [1] 6
# [1] "Ana"
# [1] 28
