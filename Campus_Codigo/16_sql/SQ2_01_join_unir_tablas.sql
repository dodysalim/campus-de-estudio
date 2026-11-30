-- SQL · SQ2 · JOIN: unir tablas
--
-- EXPLICADO FÁCIL:
-- Los datos están repartidos en cajones distintos: en uno los clientes y en otro los
-- pedidos. JOIN es poner una cinta que une a cada pedido con su cliente, usando el
-- número de identificación que comparten.
--
-- FÓRMULAS / SINTAXIS:
--   FROM a INNER JOIN b ON a.id = b.a_id
--   alias: clientes c
--   encadenar JOIN

SELECT c.nombre AS cliente, pr.nombre AS producto, p.cantidad
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN productos pr ON pr.id = p.producto_id
ORDER BY p.id;

-- --- RESULTADO ESPERADO ---
-- cliente | producto | cantidad
-- -----------------------------
-- Ana | Laptop | 1
-- Ana | Mouse | 2
-- Luis | Escritorio | 1
-- María | Silla | 2
-- María | Libro | 5
-- Sofía | Mouse | 1
-- Luis | Laptop | 1
