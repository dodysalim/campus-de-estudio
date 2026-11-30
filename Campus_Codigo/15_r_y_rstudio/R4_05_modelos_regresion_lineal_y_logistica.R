# R y RStudio · R4 · Modelos: regresión lineal y logística
#
# EXPLICADO FÁCIL:
# Un modelo de regresión traza la mejor línea entre dos cosas para predecir una a
# partir de otra, por ejemplo cuánto consume un auto según su peso.
#
# FÓRMULAS / SINTAXIS:
#   lm
#   glm(family = binomial)
#   summary
#   predict
#   residuos
#   R²
#   tidymodels
#   validación cruzada

modelo <- lm(mpg ~ wt, data = mtcars)
round(coef(modelo), 3)
round(summary(modelo)$r.squared, 3)
predict(modelo, data.frame(wt = 3))

# --- RESULTADO ESPERADO ---
# (Intercept)          wt
#      37.285      -5.344
# [1] 0.753
#        1
# 21.25171
