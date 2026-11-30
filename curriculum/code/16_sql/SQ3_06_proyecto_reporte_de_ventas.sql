-- SQL · SQ3 · Proyecto: reporte de ventas
--
-- EXPLICADO FÁCIL:
-- Ahora respondes preguntas reales del negocio: ¿quién gasta más? ¿qué producto se
-- vende más? ¿cuánto se vendió por ciudad? Es combinar JOIN, GROUP BY y ordenar para
-- dar respuestas.
--
-- FÓRMULAS / SINTAXIS:
--   ingreso = cantidad * precio
--   GROUP BY dimensión
--   ORDER BY métrica DESC
--   verificar totales

SELECT c.ciudad, pr.categoria, SUM(p.cantidad * pr.precio) AS ingresos
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN productos pr ON pr.id = p.producto_id
GROUP BY c.ciudad, pr.categoria
ORDER BY ingresos DESC;

-- --- RESULTADO ESPERADO ---
-- ciudad | categoria | ingresos
-- -----------------------------
-- Guayaquil | Tecnología | 830
-- Quito | Tecnología | 815
-- Guayaquil | Hogar | 120
-- Quito | Hogar | 120
-- Guayaquil | Papelería | 100
