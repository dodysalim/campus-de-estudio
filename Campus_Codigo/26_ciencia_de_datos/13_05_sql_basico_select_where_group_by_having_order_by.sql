-- Ciencia de Datos · 13 · SQL básico: SELECT, WHERE, GROUP BY, HAVING, ORDER BY
--
-- EXPLICADO FÁCIL:
-- SQL es el idioma para pedirle datos a una base de datos, casi como hablar en inglés:
-- SELECT (dame) estas columnas FROM (de) esta tabla WHERE (donde) se cumpla esto.
-- GROUP BY agrupa, como juntar todas las ventas de cada ciudad para sumarlas.
--
-- FÓRMULAS / SINTAXIS:
--   Funciones de agregación: COUNT, SUM, AVG, MIN, MAX

SELECT ciudad, SUM(total) AS ventas
FROM pedidos
WHERE anio = 2026
GROUP BY ciudad
HAVING SUM(total) > 10000
ORDER BY ventas DESC;
