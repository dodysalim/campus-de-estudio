-- SQL · SQ1 · Filtrar con WHERE
--
-- EXPLICADO FÁCIL:
-- WHERE es el colador: de todo el cajón, solo deja pasar las hojas que cumplen tu
-- condición, por ejemplo 'solo los clientes de Quito'.
--
-- FÓRMULAS / SINTAXIS:
--   WHERE col = valor
--   AND / OR / NOT
--   BETWEEN a AND b
--   IN ('a','b')
--   LIKE 'A%'
--   IS NULL

SELECT nombre, edad FROM clientes WHERE ciudad = 'Quito';
SELECT nombre FROM clientes WHERE edad BETWEEN 25 AND 35 AND ciudad <> 'Cuenca';
SELECT nombre FROM productos WHERE nombre LIKE 'L%';

-- --- RESULTADO ESPERADO ---
-- nombre | edad
-- -------------
-- Luis | 35
-- Sofía | 30
-- nombre
-- ------
-- Ana
-- Luis
-- Sofía
-- nombre
-- ------
-- Laptop
-- Libro
