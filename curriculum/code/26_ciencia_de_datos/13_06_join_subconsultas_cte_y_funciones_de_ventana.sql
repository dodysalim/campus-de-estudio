-- Ciencia de Datos · 13 · JOIN, subconsultas, CTE y funciones de ventana
--
-- EXPLICADO FÁCIL:
-- JOIN une dos tablas por algo en común, como juntar la lista de clientes con la de
-- pedidos usando el número de cliente. LEFT JOIN conserva todos los clientes aunque no
-- hayan comprado. Las funciones de ventana calculan cosas como «el puesto de cada
-- vendedor» sin perder el detalle.
--
-- FÓRMULAS / SINTAXIS:
--   SUM(x) OVER (PARTITION BY grupo ORDER BY fecha)

SELECT c.nombre, p.total FROM clientes c LEFT JOIN pedidos p ON c.id = p.cliente_id;
