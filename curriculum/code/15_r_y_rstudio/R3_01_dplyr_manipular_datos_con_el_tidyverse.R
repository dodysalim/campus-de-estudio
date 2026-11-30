# R y RStudio · R3 · dplyr: manipular datos con el tidyverse
#
# EXPLICADO FÁCIL:
# El tidyverse es una colección de paquetes que hace el análisis tan legible como una
# frase: 'toma los clientes, quédate con los de Quito, ordénalos por edad'. La tubería
# %>% (o |>) conecta cada paso con el siguiente.
#
# FÓRMULAS / SINTAXIS:
#   library(dplyr)
#   df %>% filter(c)
#   select()
#   mutate()
#   arrange()
#   group_by() %>% summarise()
#   left_join()

library(dplyr)
ventas <- data.frame(
  ciudad = c("Quito", "Guayaquil", "Quito", "Cuenca", "Guayaquil"),
  producto = c("Mouse", "Laptop", "Laptop", "Silla", "Mouse"),
  total = c(15, 800, 800, 60, 30)
)
ventas %>%
  filter(total > 20) %>%
  group_by(ciudad) %>%
  summarise(ingresos = sum(total)) %>%
  arrange(desc(ingresos))

# --- RESULTADO ESPERADO ---
# # A tibble: 3 × 2
#   ciudad    ingresos
#   <chr>        <dbl>
# 1 Guayaquil      830
# 2 Quito          800
# 3 Cuenca          60
