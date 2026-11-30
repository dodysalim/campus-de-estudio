-- SQL · SQ3 · CASE, texto y fechas
--
-- EXPLICADO FÁCIL:
-- CASE es un 'si... entonces...' dentro de la consulta, como un semáforo que según el
-- valor pone verde, amarillo o rojo. También hay herramientas para cortar texto y
-- trabajar con fechas.
--
-- FÓRMULAS / SINTAXIS:
--   CASE WHEN … THEN … ELSE … END
--   UPPER()
--   SUBSTR(t, i, n)
--   strftime('%m', fecha)

SELECT nombre, precio,
  CASE WHEN precio >= 100 THEN 'Caro' WHEN precio >= 20 THEN 'Medio' ELSE 'Barato' END AS rango
FROM productos;
SELECT UPPER(nombre) AS nombre, LENGTH(nombre) AS letras FROM clientes WHERE ciudad = 'Quito';
SELECT strftime('%m', fecha) AS mes, COUNT(*) AS pedidos FROM pedidos GROUP BY mes;

-- --- RESULTADO ESPERADO ---
-- nombre | precio | rango
-- -----------------------
-- Laptop | 800 | Caro
-- Mouse | 15 | Barato
-- Escritorio | 120 | Caro
-- Silla | 60 | Medio
-- Libro | 20 | Medio
-- nombre | letras
-- ---------------
-- LUIS | 4
-- SOFíA | 5
-- mes | pedidos
-- -------------
-- 01 | 2
-- 02 | 2
-- 03 | 3
