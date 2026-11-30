-- SQL · SQ5 · ETL, ELT y calidad de datos
--
-- EXPLICADO FÁCIL:
-- Mover datos es fácil; confiar en ellos es lo difícil. La calidad se verifica con
-- pruebas automáticas, igual que el software: ¿hay duplicados?, ¿faltan datos?, ¿los
-- totales cuadran?
--
-- FÓRMULAS / SINTAXIS:
--   ETL vs ELT
--   dbt
--   capas raw/staging/marts
--   pruebas de calidad
--   idempotencia
--   linaje

-- Prueba de calidad: claves duplicadas
SELECT id, COUNT(*) AS veces FROM clientes GROUP BY id HAVING COUNT(*) > 1;
-- Prueba de integridad: pedidos sin cliente
SELECT p.id FROM pedidos p LEFT JOIN clientes c ON c.id = p.cliente_id WHERE c.id IS NULL;
-- Conciliación de totales
SELECT SUM(cantidad) AS unidades FROM pedidos

-- --- RESULTADO ESPERADO ---
-- id | veces
-- ----------
-- id
-- --
-- unidades
-- --------
-- 13
