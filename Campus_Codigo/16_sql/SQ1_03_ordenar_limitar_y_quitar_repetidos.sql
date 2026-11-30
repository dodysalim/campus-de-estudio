-- SQL · SQ1 · Ordenar, limitar y quitar repetidos
--
-- EXPLICADO FÁCIL:
-- Ordenar es poner la fila de personas por estatura; limitar es quedarte con las
-- primeras tres; DISTINCT es decir 'no me repitas ciudades'.
--
-- FÓRMULAS / SINTAXIS:
--   ORDER BY col DESC
--   LIMIT 3
--   SELECT DISTINCT col
--   col AS alias

SELECT nombre, precio FROM productos ORDER BY precio DESC LIMIT 3;
SELECT DISTINCT ciudad FROM clientes;
SELECT nombre, precio * 1.12 AS precio_con_iva FROM productos WHERE categoria = 'Hogar';

-- --- RESULTADO ESPERADO ---
-- nombre | precio
-- ---------------
-- Laptop | 800
-- Escritorio | 120
-- Silla | 60
-- ciudad
-- ------
-- Guayaquil
-- Quito
-- Cuenca
-- nombre | precio_con_iva
-- -----------------------
-- Escritorio | 134.4
-- Silla | 67.2
