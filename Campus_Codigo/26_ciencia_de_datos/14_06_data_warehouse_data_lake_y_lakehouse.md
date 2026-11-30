**Ciencia de Datos · 14**

# 14.6 · Data warehouse, data lake y lakehouse

### Explicado fácil
El data lake es una despensa grande donde guardas todo tal como llega, barato. El data warehouse es el refrigerador organizado con todo listo para cocinar. El lakehouse combina ambos: la capacidad de la despensa con el orden del refrigerador.

### Explicación completa
Warehouse: datos estructurados y limpios para BI (BigQuery, Snowflake, Redshift). Lake: datos crudos de cualquier tipo, barato (S3, ADLS). Lakehouse: combina ambos con formatos abiertos (Delta Lake, Iceberg). Arquitectura medallón: bronce (crudo) → plata (limpio) → oro (listo para negocio).


### Ejemplo

```
Logs de la app (crudos) van al lake; las tablas de ventas limpias, al warehouse.
```

### Pregunta de práctica
Almacenar grandes volúmenes de datos crudos de cualquier formato a bajo costo es propio de un:
- A) Data warehouse
- B) Data lake
- C) Excel
- D) Índice

<details><summary>Ver respuesta</summary>

**B**. Data lake.

</details>
