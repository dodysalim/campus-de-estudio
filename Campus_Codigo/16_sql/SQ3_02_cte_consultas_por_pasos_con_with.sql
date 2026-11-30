-- SQL · SQ3 · CTE: consultas por pasos con WITH
--
-- EXPLICADO FÁCIL:
-- Una CTE es dividir un problema grande en pasos con nombre, como una receta con mise
-- en place: 'primero preparo la salsa, luego armo el plato'. Hace que la consulta se
-- lea de arriba hacia abajo.
--
-- FÓRMULAS / SINTAXIS:
--   WITH t AS (SELECT …) SELECT … FROM t
--   varias CTE separadas por comas

WITH totales AS (
  SELECT p.cliente_id, SUM(p.cantidad * pr.precio) AS gasto
  FROM pedidos p JOIN productos pr ON pr.id = p.producto_id
  GROUP BY p.cliente_id
)
SELECT c.nombre, t.gasto FROM totales t JOIN clientes c ON c.id = t.cliente_id ORDER BY t.gasto DESC;

-- --- RESULTADO ESPERADO ---
-- nombre | gasto
-- --------------
-- Luis | 920
-- Ana | 830
-- María | 220
-- Sofía | 15
