-- SQL · SQ3 · Funciones de ventana
--
-- EXPLICADO FÁCIL:
-- Una función de ventana te deja mirar al grupo sin perder las filas, como poner a
-- cada alumno su posición en la clase sin quitarlo de la lista. Sirve para rankings,
-- acumulados y comparar con la fila anterior.
--
-- FÓRMULAS / SINTAXIS:
--   ROW_NUMBER() OVER (ORDER BY x)
--   RANK()
--   SUM(x) OVER (PARTITION BY y ORDER BY z)
--   LAG(x)

SELECT nombre, categoria, precio,
  RANK() OVER (PARTITION BY categoria ORDER BY precio DESC) AS puesto
FROM productos;
SELECT id, cantidad, SUM(cantidad) OVER (ORDER BY id) AS acumulado FROM pedidos;

-- --- RESULTADO ESPERADO ---
-- nombre | categoria | precio | puesto
-- ------------------------------------
-- Escritorio | Hogar | 120 | 1
-- Silla | Hogar | 60 | 2
-- Libro | Papelería | 20 | 1
-- Laptop | Tecnología | 800 | 1
-- Mouse | Tecnología | 15 | 2
-- id | cantidad | acumulado
-- -------------------------
-- 1 | 1 | 1
-- 2 | 2 | 3
-- 3 | 1 | 4
-- 4 | 2 | 6
-- 5 | 5 | 11
-- 6 | 1 | 12
-- 7 | 1 | 13
