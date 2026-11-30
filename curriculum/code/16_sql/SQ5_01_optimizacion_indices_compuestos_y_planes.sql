-- SQL · SQ5 · Optimización: índices compuestos y planes
--
-- EXPLICADO FÁCIL:
-- Un índice compuesto es un directorio ordenado primero por apellido y luego por
-- nombre: sirve para buscar por apellido, o apellido y nombre, pero no solo por
-- nombre. El orden de las columnas importa.
--
-- FÓRMULAS / SINTAXIS:
--   EXPLAIN
--   índice compuesto (prefijo izquierdo)
--   índice cubriente
--   predicados sargables
--   evitar SELECT *

CREATE INDEX idx_ped ON pedidos(cliente_id, fecha);
EXPLAIN QUERY PLAN SELECT fecha FROM pedidos WHERE cliente_id = 3 AND fecha >= '2026-02-01';
EXPLAIN QUERY PLAN SELECT * FROM pedidos WHERE fecha >= '2026-02-01'

-- --- RESULTADO ESPERADO ---
-- id | parent | notused | detail
-- ------------------------------
-- 2 | 0 | 0 | SEARCH pedidos USING COVERING INDEX idx_ped (cliente_id=? AND fecha>?)
-- id | parent | notused | detail
-- ------------------------------
-- 2 | 0 | 0 | SCAN pedidos
