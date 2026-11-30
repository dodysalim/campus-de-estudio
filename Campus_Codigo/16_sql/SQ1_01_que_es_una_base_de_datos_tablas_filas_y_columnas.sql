-- SQL · SQ1 · ¿Qué es una base de datos? Tablas, filas y columnas
--
-- EXPLICADO FÁCIL:
-- Una base de datos es un archivero ordenado. Cada cajón es una tabla (por ejemplo
-- clientes), cada hoja es una fila (un cliente) y cada dato de la hoja es una columna
-- (nombre, ciudad, edad). SQL es el idioma con el que le pides al archivero lo que
-- necesitas. En este libro usaremos tres tablas: clientes, productos y pedidos.
--
-- FÓRMULAS / SINTAXIS:
--   SELECT col1, col2 FROM tabla;
--   SELECT * FROM tabla;
--   -- comentario

SELECT * FROM clientes;
SELECT nombre, precio FROM productos;

-- --- RESULTADO ESPERADO ---
-- id | nombre | ciudad | edad
-- ---------------------------
-- 1 | Ana | Guayaquil | 28
-- 2 | Luis | Quito | 35
-- 3 | María | Guayaquil | 41
-- 4 | Pedro | Cuenca | 22
-- 5 | Sofía | Quito | 30
-- nombre | precio
-- ---------------
-- Laptop | 800
-- Mouse | 15
-- Escritorio | 120
-- Silla | 60
-- Libro | 20
