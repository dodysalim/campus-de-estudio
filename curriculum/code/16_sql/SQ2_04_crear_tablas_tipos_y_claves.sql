-- SQL · SQ2 · Crear tablas, tipos y claves
--
-- EXPLICADO FÁCIL:
-- Antes de guardar datos hay que diseñar el cajón: qué columnas tendrá y qué se
-- permite escribir en cada una. Una clave primaria es como la cédula: identifica a
-- cada fila de forma única.
--
-- FÓRMULAS / SINTAXIS:
--   CREATE TABLE t (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL)
--   FOREIGN KEY
--   ALTER TABLE
--   DROP TABLE

CREATE TABLE empleados (
  id INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL,
  sueldo REAL DEFAULT 500
);
INSERT INTO empleados (id, nombre) VALUES (1, 'Rosa');
SELECT * FROM empleados;

-- --- RESULTADO ESPERADO ---
-- id | nombre | sueldo
-- --------------------
-- 1 | Rosa | 500
