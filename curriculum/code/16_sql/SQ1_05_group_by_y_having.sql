-- SQL · SQ1 · GROUP BY y HAVING
--
-- EXPLICADO FÁCIL:
-- GROUP BY es armar montoncitos por ciudad y luego resumir cada montón: cuántos
-- clientes hay en Quito, cuántos en Guayaquil. HAVING es filtrar esos montones ya
-- resumidos.
--
-- FÓRMULAS / SINTAXIS:
--   GROUP BY col
--   HAVING COUNT(*) > 1
--   orden: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY

SELECT ciudad, COUNT(*) AS clientes, ROUND(AVG(edad), 1) AS edad_media FROM clientes GROUP BY ciudad;
SELECT categoria, SUM(precio) AS total FROM productos GROUP BY categoria HAVING SUM(precio) > 100;

-- --- RESULTADO ESPERADO ---
-- ciudad | clientes | edad_media
-- ------------------------------
-- Cuenca | 1 | 22
-- Guayaquil | 2 | 34.5
-- Quito | 2 | 32.5
-- categoria | total
-- -----------------
-- Hogar | 180
-- Tecnología | 815
