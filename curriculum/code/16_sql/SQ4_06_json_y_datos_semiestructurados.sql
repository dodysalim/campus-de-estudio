-- SQL · SQ4 · JSON y datos semiestructurados
--
-- EXPLICADO FÁCIL:
-- Hoy muchos datos llegan como JSON (una ficha con campos anidados). Las bases
-- modernas pueden guardarlo y consultarlo sin tener que dividirlo en columnas.
--
-- FÓRMULAS / SINTAXIS:
--   json_extract(col, '$.campo')
--   col ->> 'campo'
--   JSONB
--   aplanar arreglos
--   columnas vs JSON

CREATE TABLE eventos (id INTEGER, datos TEXT);
INSERT INTO eventos VALUES (1, '{"usuario": "Ana", "accion": "compra", "total": 45.5}'), (2, '{"usuario": "Luis", "accion": "visita", "total": 0}');
SELECT id, json_extract(datos, '$.usuario') AS usuario, json_extract(datos, '$.total') AS total FROM eventos WHERE json_extract(datos, '$.accion') = 'compra'

-- --- RESULTADO ESPERADO ---
-- id | usuario | total
-- --------------------
-- 1 | Ana | 45.5
