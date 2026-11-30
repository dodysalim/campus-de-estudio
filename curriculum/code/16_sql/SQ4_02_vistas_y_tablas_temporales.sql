-- SQL · SQ4 · Vistas y tablas temporales
--
-- EXPLICADO FÁCIL:
-- Una vista es una ventana con nombre hacia una consulta: guarda la pregunta, no las
-- respuestas. Así tu equipo reutiliza la misma lógica y no cada quien escribe la suya.
--
-- FÓRMULAS / SINTAXIS:
--   CREATE VIEW v AS SELECT …
--   DROP VIEW
--   vista materializada
--   CREATE TEMP TABLE

CREATE VIEW ingresos_por_ciudad AS
SELECT c.ciudad, SUM(p.cantidad * pr.precio) AS ingresos
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN productos pr ON pr.id = p.producto_id
GROUP BY c.ciudad;
SELECT * FROM ingresos_por_ciudad ORDER BY ingresos DESC

-- --- RESULTADO ESPERADO ---
-- ciudad | ingresos
-- -----------------
-- Guayaquil | 1050
-- Quito | 935
