-- SQL · SQ2 · INSERT, UPDATE y DELETE
--
-- EXPLICADO FÁCIL:
-- Hasta aquí solo mirábamos el archivero; ahora lo modificamos: INSERT agrega una hoja
-- nueva, UPDATE corrige un dato y DELETE rompe una hoja. DELETE sin condición es como
-- vaciar el cajón entero: ¡cuidado!
--
-- FÓRMULAS / SINTAXIS:
--   INSERT INTO t (a,b) VALUES (…)
--   UPDATE t SET a=… WHERE …
--   DELETE FROM t WHERE …
--   BEGIN / COMMIT / ROLLBACK

INSERT INTO clientes (id, nombre, ciudad, edad) VALUES (6, 'Carlos', 'Loja', 45);
UPDATE clientes SET ciudad = 'Quito' WHERE nombre = 'Pedro';
DELETE FROM clientes WHERE id = 6;
SELECT id, nombre, ciudad FROM clientes ORDER BY id;

-- --- RESULTADO ESPERADO ---
-- id | nombre | ciudad
-- --------------------
-- 1 | Ana | Guayaquil
-- 2 | Luis | Quito
-- 3 | María | Guayaquil
-- 4 | Pedro | Quito
-- 5 | Sofía | Quito
