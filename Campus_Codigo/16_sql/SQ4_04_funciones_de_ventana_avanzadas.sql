-- SQL · SQ4 · Funciones de ventana avanzadas
--
-- EXPLICADO FÁCIL:
-- Con LAG miras la fila anterior para comparar 'hoy contra ayer'; con acumulados ves
-- cuánto llevas sumado; con NTILE repartes a todos en grupos iguales, como dividir a
-- los alumnos en cuartiles.
--
-- FÓRMULAS / SINTAXIS:
--   LAG(x) OVER (ORDER BY f)
--   SUM(x) OVER (ORDER BY f ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
--   NTILE(4)
--   FIRST_VALUE

SELECT fecha, cantidad,
  LAG(cantidad) OVER (ORDER BY fecha) AS anterior,
  SUM(cantidad) OVER (ORDER BY fecha) AS acumulado,
  ROUND(AVG(cantidad) OVER (ORDER BY fecha ROWS BETWEEN 1 PRECEDING AND CURRENT ROW), 2) AS media_movil
FROM pedidos ORDER BY fecha

-- --- RESULTADO ESPERADO ---
-- fecha | cantidad | anterior | acumulado | media_movil
-- ----------------------------------------
-- 2026-01-10 | 1 |  | 1 | 1
-- 2026-01-12 | 2 | 1 | 3 | 1.5
-- 2026-02-03 | 1 | 2 | 4 | 1.5
-- 2026-02-15 | 2 | 1 | 6 | 1.5
-- 2026-03-01 | 5 | 2 | 11 | 3.5
-- 2026-03-09 | 1 | 5 | 12 | 3
-- 2026-03-20 | 1 | 1 | 13 | 1
