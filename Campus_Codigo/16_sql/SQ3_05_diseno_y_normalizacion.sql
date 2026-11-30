-- SQL · SQ3 · Diseño y normalización
--
-- EXPLICADO FÁCIL:
-- Normalizar es no repetir información: en lugar de escribir la dirección del cliente
-- en cada pedido, guardas al cliente una vez y los pedidos apuntan a él. Así, si
-- cambia de dirección, la cambias en un solo lugar.
--
-- FÓRMULAS / SINTAXIS:
--   1FN atómico
--   2FN dependencia total de la clave
--   3FN sin dependencias transitivas
--   uno a muchos
--   muchos a muchos → tabla intermedia

-- Relación muchos a muchos: pedidos conecta clientes y productos
SELECT c.nombre, COUNT(DISTINCT p.producto_id) AS productos_distintos
FROM clientes c JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.nombre ORDER BY c.nombre;

-- --- RESULTADO ESPERADO ---
-- nombre | productos_distintos
-- ----------------------------
-- Ana | 2
-- Luis | 2
-- María | 2
-- Sofía | 1
