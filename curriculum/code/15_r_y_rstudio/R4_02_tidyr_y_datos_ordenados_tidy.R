# R y RStudio · R4 · tidyr y datos ordenados (tidy)
#
# EXPLICADO FÁCIL:
# Datos ordenados significa: cada variable en una columna, cada observación en una
# fila. Si tu tabla tiene una columna por mes (ene, feb, mar...), la 'alargas' para
# que haya una columna 'mes' y otra 'valor'.
#
# FÓRMULAS / SINTAXIS:
#   pivot_longer
#   pivot_wider
#   separate
#   unite
#   drop_na
#   read_csv
#   lubridate::ymd

library(tidyr)
ancho <- data.frame(producto = c("A","B"), ene = c(10, 7), feb = c(12, 9))
largo <- pivot_longer(ancho, cols = c(ene, feb), names_to = "mes", values_to = "ventas")
largo

# --- RESULTADO ESPERADO ---
# # A tibble: 4 × 3
#   producto mes   ventas
#   <chr>    <chr>  <dbl>
# 1 A        ene       10
# 2 A        feb       12
# 3 B        ene        7
# 4 B        feb        9
