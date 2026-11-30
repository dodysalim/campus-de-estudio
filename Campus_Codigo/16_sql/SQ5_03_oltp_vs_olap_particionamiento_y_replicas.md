**SQL · SQ5**

# SQ5.3 · OLTP vs OLAP, particionamiento y réplicas

### Explicado fácil
Un sistema OLTP es la caja registradora (muchas operaciones pequeñas); uno OLAP es la oficina del gerente (pocas consultas enormes). Mezclarlos suele salir mal, por eso se separan.

### Desarrollo
**OLTP vs OLAP.**

| | OLTP | OLAP |
|---|---|---|
| Carga | transacciones cortas, muchas escrituras | análisis de gran volumen, lecturas masivas |
| Modelo | normalizado | desnormalizado (estrella) |
| Almacenamiento | por filas | columnar |
| Motores | PostgreSQL, MySQL, SQL Server | BigQuery, Snowflake, Redshift, ClickHouse |

**Escalar:** índices, **particionamiento** (por fecha o región), **réplicas** de lectura, *sharding* (repartir datos entre servidores), caché y colas. El **teorema CAP** recuerda que, ante una partición de red, hay que elegir entre consistencia y disponibilidad.

### Fórmulas y reglas

```sql
OLTP
OLAP
almacenamiento columnar
particionamiento
sharding
réplicas
CAP
```


### Otro ejemplo

```
Comparación rápida:
                 OLTP                    OLAP
Ejemplo          Tienda en línea         Análisis de ventas
Operaciones      Muchas, pequeñas        Pocas, enormes
Modelo           Normalizado             Estrella / columnar
Motor típico     PostgreSQL, MySQL       BigQuery, Snowflake
Prioridad        Latencia y consistencia Velocidad de análisis
```

### Ejercicios
1. ¿Qué es el particionamiento?
2. ¿Para qué sirven las réplicas de lectura?
3. ¿Qué dice el teorema CAP?

<details><summary>Ver respuestas</summary>

1. Dividir una tabla grande en partes (por fecha, región…)
2. Para repartir las consultas de lectura
3. Ante una partición de red hay que elegir entre consistencia y disponibilidad

</details>

### Pregunta de práctica
¿Qué tipo de sistema soporta miles de transacciones pequeñas por segundo?
- A) OLAP
- B) Data lake
- C) BI
- D) OLTP

<details><summary>Ver respuesta</summary>

**D**. OLTP está optimizado para transacciones.

</details>
