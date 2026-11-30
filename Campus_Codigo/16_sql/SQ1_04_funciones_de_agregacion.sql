-- SQL · SQ1 · Funciones de agregación
--
-- EXPLICADO FÁCIL:
-- Resumir es preguntar cuántos, cuánto suman y cuánto promedian: contar los cajones,
-- sumar el dinero, sacar el promedio. Todo el cajón se convierte en un solo número.
--
-- FÓRMULAS / SINTAXIS:
--   COUNT(*)
--   SUM(col)
--   AVG(col)
--   MIN(col)
--   MAX(col)
--   ROUND(x, 2)

SELECT COUNT(*) AS total_clientes FROM clientes;
SELECT SUM(precio) AS suma, AVG(precio) AS promedio, MAX(precio) AS mas_caro FROM productos;
SELECT ROUND(AVG(edad), 1) AS edad_media FROM clientes WHERE ciudad = 'Quito';

-- --- RESULTADO ESPERADO ---
-- total_clientes
-- --------------
-- 5
-- suma | promedio | mas_caro
-- --------------------------
-- 1015 | 203 | 800
-- edad_media
-- ----------
-- 32.5
