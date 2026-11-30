# R y RStudio · R4 · Estadística: pruebas de hipótesis y correlación
#
# EXPLICADO FÁCIL:
# Una prueba de hipótesis pregunta: '¿lo que veo pudo pasar por pura casualidad?'. El
# valor p te dice qué tan probable es ver algo así si no hubiera ningún efecto real.
# Si es muy pequeño (menos de 0,05), sospechamos que el efecto es real.
#
# FÓRMULAS / SINTAXIS:
#   t.test
#   chisq.test
#   cor.test
#   shapiro.test
#   aov
#   valor p
#   intervalo de confianza

a <- c(5.1, 4.9, 5.6, 5.8, 6.0, 5.4)
b <- c(6.2, 6.8, 6.5, 7.1, 6.9, 6.6)
r <- t.test(a, b)
round(r$p.value, 4)
round(cor(mtcars$wt, mtcars$mpg), 3)

# --- RESULTADO ESPERADO ---
# [1] 1e-04
# [1] -0.868
