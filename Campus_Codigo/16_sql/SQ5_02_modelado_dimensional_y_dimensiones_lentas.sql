-- SQL · SQ5 · Modelado dimensional y dimensiones lentas
--
-- EXPLICADO FÁCIL:
-- Para analizar, los datos se organizan distinto que para operar: una tabla central de
-- hechos (las ventas) y dimensiones alrededor (quién, qué, cuándo, dónde). Y si un
-- cliente se muda, queremos recordar dónde vivía cuando compró.
--
-- FÓRMULAS / SINTAXIS:
--   hechos + dimensiones
--   grano
--   claves sustitutas
--   SCD tipo 1 / 2 / 3
--   estrella

CREATE TABLE dim_cliente (sk INTEGER PRIMARY KEY, id_cliente INTEGER, ciudad TEXT, desde TEXT, hasta TEXT, actual INTEGER);
INSERT INTO dim_cliente VALUES (1, 10, 'Quito', '2025-01-01', '2026-03-01', 0), (2, 10, 'Guayaquil', '2026-03-01', '9999-12-31', 1);
SELECT id_cliente, ciudad, desde, hasta FROM dim_cliente WHERE actual = 1;
SELECT ciudad FROM dim_cliente WHERE id_cliente = 10 AND '2025-06-15' >= desde AND '2025-06-15' < hasta

-- --- RESULTADO ESPERADO ---
-- id_cliente | ciudad | desde | hasta
-- -----------------------------------
-- 10 | Guayaquil | 2026-03-01 | 9999-12-31
-- ciudad
-- ------
-- Quito
