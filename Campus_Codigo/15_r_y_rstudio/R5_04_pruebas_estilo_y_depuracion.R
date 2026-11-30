# R y RStudio · R5 · Pruebas, estilo y depuración
#
# EXPLICADO FÁCIL:
# Un código senior no solo funciona: tiene pruebas que lo protegen, un estilo uniforme
# que cualquiera entiende y se puede depurar sin sufrir.
#
# FÓRMULAS / SINTAXIS:
#   test_that
#   expect_equal
#   covr
#   styler
#   lintr
#   browser()
#   tryCatch
#   on.exit

library(testthat)
test_that("con_iva calcula bien", {
  expect_equal(con_iva(100), 115)
  expect_equal(con_iva(100, 0.12), 112)
  expect_error(con_iva(-5))
})

resultado <- tryCatch(log(-1), warning = function(w) "aviso capturado")
resultado

# --- RESULTADO ESPERADO ---
# Test passed 🎉
# [1] "aviso capturado"
