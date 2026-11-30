# R y RStudio · R3 · Regresión lineal
#
# EXPLICADO FÁCIL:
# La regresión busca la mejor línea recta que describe cómo cambia una cosa cuando
# cambia otra: por ejemplo, cuánto sube el precio de una casa por cada metro cuadrado
# extra.
#
# FÓRMULAS / SINTAXIS:
#   lm(y ~ x, data = df)
#   coef(m)
#   summary(m)$r.squared
#   predict(m, nuevos)
#   cor(x, y)

x <- c(1, 2, 3, 4, 5)
y <- c(2.1, 3.9, 6.2, 7.8, 10.1)
modelo <- lm(y ~ x)
round(coef(modelo), 2)
round(cor(x, y), 4)
round(summary(modelo)$r.squared, 4)
round(predict(modelo, data.frame(x = 6)), 2)

# --- RESULTADO ESPERADO ---
# (Intercept)           x
#        0.05        1.99
# [1] 0.9987
# [1] 0.9973
#     1
# 11.99
