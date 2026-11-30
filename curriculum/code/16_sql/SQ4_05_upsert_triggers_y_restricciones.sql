-- SQL · SQ4 · UPSERT, triggers y restricciones
--
-- EXPLICADO FÁCIL:
-- Un upsert es 'inserta si no existe, actualiza si ya existe' en un solo paso. Un
-- trigger es una alarma automática: cuando ocurre un cambio en una tabla, la base
-- ejecuta otra acción por sí sola.
--
-- FÓRMULAS / SINTAXIS:
--   INSERT … ON CONFLICT(id) DO UPDATE SET …
--   MERGE
--   CREATE TRIGGER
--   CHECK
--   ON DELETE CASCADE

CREATE TABLE stock (producto TEXT PRIMARY KEY, cantidad INTEGER CHECK (cantidad >= 0));
CREATE TABLE auditoria (producto TEXT, nueva_cantidad INTEGER);
CREATE TRIGGER t_stock AFTER UPDATE ON stock BEGIN INSERT INTO auditoria VALUES (NEW.producto, NEW.cantidad); END;
INSERT INTO stock VALUES ('mouse', 10);
INSERT INTO stock VALUES ('mouse', 25) ON CONFLICT(producto) DO UPDATE SET cantidad = excluded.cantidad;
SELECT * FROM stock;
SELECT * FROM auditoria

-- --- RESULTADO ESPERADO ---
-- producto | cantidad
-- -------------------
-- mouse | 25
-- producto | nueva_cantidad
-- -------------------------
-- mouse | 25
