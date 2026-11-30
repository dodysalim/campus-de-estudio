# R y RStudio · R5 · Crear paquetes de R
#
# EXPLICADO FÁCIL:
# Un paquete es una caja ordenada con tus funciones, su manual y sus pruebas, lista
# para compartir con tu equipo o con el mundo.
#
# FÓRMULAS / SINTAXIS:
#   usethis::create_package
#   roxygen2
#   devtools::check
#   DESCRIPTION
#   NAMESPACE
#   testthat
#   pkgdown

#' Calcula el IVA
#' @param precio Precio sin IVA.
#' @param tasa Tasa de IVA (por defecto 0.15).
#' @return Precio con IVA.
#' @export
con_iva <- function(precio, tasa = 0.15) {
  stopifnot(is.numeric(precio), precio >= 0)
  round(precio * (1 + tasa), 2)
}
