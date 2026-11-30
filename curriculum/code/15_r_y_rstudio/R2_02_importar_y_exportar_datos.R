# R y RStudio · R2 · Importar y exportar datos
#
# EXPLICADO FÁCIL:
# Casi nunca escribes los datos a mano: los lees desde un archivo CSV o Excel,
# trabajas y guardas el resultado.
#
# FÓRMULAS / SINTAXIS:
#   read.csv("a.csv")
#   write.csv(df, "b.csv", row.names = FALSE)
#   readxl::read_excel
#   getwd()
#   setwd()

ventas <- data.frame(mes = c("Ene", "Feb", "Mar"), total = c(100, 150, 120))
write.csv(ventas, "ventas.csv", row.names = FALSE)
otra <- read.csv("ventas.csv")
otra
str(otra)

# --- RESULTADO ESPERADO ---
#   mes total
# 1 Ene   100
# 2 Feb   150
# 3 Mar   120
# 'data.frame':	3 obs. of  2 variables:
#  $ mes  : chr  "Ene" "Feb" "Mar"
#  $ total: int  100 150 120
