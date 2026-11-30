-- SQL · SQ2 · LEFT JOIN y valores nulos
--
-- EXPLICADO FÁCIL:
-- LEFT JOIN es decir 'muéstrame todos los clientes, tengan pedidos o no'. A los que no
-- tienen pedido les pone un espacio vacío (NULL). Sirve para descubrir quién no
-- compró.
--
-- FÓRMULAS / SINTAXIS:
--   LEFT JOIN … ON …
--   WHERE b.id IS NULL
--   COALESCE(col, 0)

SELECT c.nombre, COUNT(p.id) AS pedidos
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.id, c.nombre
ORDER BY c.id;
SELECT c.nombre FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id WHERE p.id IS NULL;

-- --- RESULTADO ESPERADO ---
-- nombre | pedidos
-- ----------------
-- Ana | 2
-- Luis | 2
-- María | 2
-- Pedro | 0
-- Sofía | 1
-- nombre
-- ------
-- Pedro
