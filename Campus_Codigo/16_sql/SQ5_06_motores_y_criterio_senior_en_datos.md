**SQL · SQ5**

# SQ5.6 · Motores y criterio senior en datos

### Explicado fácil
Cada motor habla SQL con acento propio. Un senior sabe qué se mantiene igual, qué cambia y cuándo usar cada herramienta.

### Desarrollo
**Diferencias entre motores.**

| Tema | Variantes |
|---|---|
| Límite de filas | `LIMIT` (PostgreSQL, MySQL), `TOP` (SQL Server), `FETCH FIRST` (Oracle) |
| Concatenar | `\|\|` o `CONCAT` |
| Nulos | `COALESCE`, `ISNULL`, `NVL` |
| Auto numeración | `SERIAL`, `IDENTITY`, `AUTO_INCREMENT` |
| Procedimientos | PL/pgSQL, T-SQL, PL/SQL |

**Criterio senior.** Modela pensando en los casos de uso, lee planes de ejecución, mide, documenta supuestos y trata los datos como un producto: calidad, seguridad y costo.

#### 💬 Conversación de estudio: «Datos en producción»

**Arquitecta Elisa:** OLTP atiende transacciones del día a día; OLAP, análisis. Para análisis modelamos en dimensiones y hechos.

**Ingeniero Marco:** ¿Y cuando crece mucho?

**Elisa:** Particionamiento, réplicas de lectura, índices compuestos y control de accesos. Y ETL o ELT con controles de calidad.

### Fórmulas y reglas

```sql
LIMIT / TOP / FETCH FIRST
COALESCE / ISNULL / NVL
SERIAL / IDENTITY
T-SQL
PL/pgSQL
PL/SQL
```


### Otro ejemplo

```
Lista de verificación para consultas profesionales:
☐ ¿Está claro el grano del resultado?
☐ ¿Los JOIN pueden multiplicar filas por error?
☐ ¿Se manejan los NULL?
☐ ¿Hay índices para los filtros y uniones?
☐ ¿Se usan CTE y nombres claros?
☐ ¿Los totales cuadran con la fuente?
☐ ¿Se probó con datos reales y casos límite?
```

### Ejercicios
1. ¿Cuál es un riesgo típico de un JOIN?
2. ¿Qué función maneja nulos en varios motores?
3. ¿Qué es T-SQL?

<details><summary>Ver respuestas</summary>

1. Multiplicar filas por claves no únicas
2. COALESCE
3. El dialecto de SQL de SQL Server

</details>

### Pregunta de práctica
¿Cómo se limita el número de filas en SQL Server?
- A) FETCH
- B) TOP
- C) ROWNUM
- D) LIMIT

<details><summary>Ver respuesta</summary>

**B**. SQL Server usa SELECT TOP n.

</details>
