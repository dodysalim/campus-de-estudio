-- SQL · SQ2 · Subconsultas
--
-- EXPLICADO FÁCIL:
-- Una subconsulta es una pregunta dentro de otra pregunta: 'dime los productos más
-- caros que el precio promedio'. Primero se calcula el promedio y luego se compara.
--
-- FÓRMULAS / SINTAXIS:
--   WHERE col > (SELECT AVG(col) FROM t)
--   WHERE id IN (SELECT …)
--   EXISTS (SELECT …)

SELECT nombre, precio FROM productos WHERE precio > (SELECT AVG(precio) FROM productos);
SELECT nombre FROM clientes WHERE id IN (SELECT cliente_id FROM pedidos WHERE cantidad >= 2);

-- --- RESULTADO ESPERADO ---
-- nombre | precio
-- ---------------
-- Laptop | 800
-- nombre
-- ------
-- Ana
-- María
