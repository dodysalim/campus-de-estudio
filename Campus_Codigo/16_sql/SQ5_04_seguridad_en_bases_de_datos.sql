-- SQL · SQ5 · Seguridad en bases de datos
--
-- EXPLICADO FÁCIL:
-- Una base de datos guarda lo más valioso de una empresa. Se protege con llaves
-- distintas para cada persona, cerrando las puertas que no se usan y revisando quién
-- entró.
--
-- FÓRMULAS / SINTAXIS:
--   GRANT / REVOKE
--   roles
--   parámetros
--   TLS
--   cifrado en reposo
--   enmascarar PII
--   auditoría
--   backups

-- PostgreSQL
CREATE ROLE analista LOGIN PASSWORD 'cambiar-esta-clave';
GRANT SELECT ON ventas, productos TO analista;
REVOKE ALL ON clientes FROM analista;

-- Vista que oculta datos sensibles
CREATE VIEW clientes_publico AS
SELECT id, ciudad FROM clientes;
GRANT SELECT ON clientes_publico TO analista;
