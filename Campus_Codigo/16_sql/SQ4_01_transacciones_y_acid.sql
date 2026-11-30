-- SQL · SQ4 · Transacciones y ACID
--
-- EXPLICADO FÁCIL:
-- Una transacción es un paquete de pasos que se cumplen todos o ninguno, como una
-- transferencia bancaria: si se descuenta de una cuenta, también debe abonarse a la
-- otra. Si algo falla a la mitad, se deshace todo.
--
-- FÓRMULAS / SINTAXIS:
--   BEGIN
--   COMMIT
--   ROLLBACK
--   ACID
--   niveles de aislamiento
--   deadlock

CREATE TABLE cuentas (id INTEGER PRIMARY KEY, titular TEXT, saldo REAL);
INSERT INTO cuentas VALUES (1, 'Ana', 100), (2, 'Luis', 50);
BEGIN;
UPDATE cuentas SET saldo = saldo - 30 WHERE id = 1;
UPDATE cuentas SET saldo = saldo + 30 WHERE id = 2;
COMMIT;
SELECT titular, saldo FROM cuentas ORDER BY id;
BEGIN;
UPDATE cuentas SET saldo = 0 WHERE id = 1;
ROLLBACK;
SELECT titular, saldo FROM cuentas ORDER BY id

-- --- RESULTADO ESPERADO ---
-- titular | saldo
-- ---------------
-- Ana | 70
-- Luis | 80
-- titular | saldo
-- ---------------
-- Ana | 70
-- Luis | 80
