-- SQL · SQ3 · Índices y rendimiento
--
-- EXPLICADO FÁCIL:
-- Un índice es el índice alfabético al final de un libro: en vez de leer todas las
-- páginas, vas directo al tema. Acelera las búsquedas, pero ocupa espacio y hace más
-- lentas las escrituras.
--
-- FÓRMULAS / SINTAXIS:
--   CREATE INDEX idx ON t(col)
--   EXPLAIN QUERY PLAN …
--   evitar SELECT *
--   evitar funciones sobre columnas filtradas

CREATE INDEX idx_pedidos_cliente ON pedidos(cliente_id);
EXPLAIN QUERY PLAN SELECT * FROM pedidos WHERE cliente_id = 3;

-- --- RESULTADO ESPERADO ---
-- id | parent | notused | detail
-- ------------------------------
-- 3 | 0 | 0 | SEARCH pedidos USING INDEX idx_pedidos_cliente (cliente_id=?)
