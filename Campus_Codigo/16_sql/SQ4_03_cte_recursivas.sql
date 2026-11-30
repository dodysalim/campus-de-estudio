-- SQL · SQ4 · CTE recursivas
--
-- EXPLICADO FÁCIL:
-- Una consulta recursiva se llama a sí misma, como las muñecas rusas: abres una y
-- aparece otra dentro. Sirve para recorrer organigramas, categorías con subcategorías
-- o rutas.
--
-- FÓRMULAS / SINTAXIS:
--   WITH RECURSIVE t AS (ancla UNION ALL recursiva) SELECT …
--   condición de parada
--   jerarquías

WITH RECURSIVE numeros(n) AS (
  SELECT 1
  UNION ALL
  SELECT n + 1 FROM numeros WHERE n < 5
)
SELECT n, n * n AS cuadrado FROM numeros

-- --- RESULTADO ESPERADO ---
-- n | cuadrado
-- ------------
-- 1 | 1
-- 2 | 4
-- 3 | 9
-- 4 | 16
-- 5 | 25
