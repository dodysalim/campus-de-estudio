**Ciencia de Datos · 14**

# 14.12 · Calidad, observabilidad, gobierno y DataOps

### Explicado fácil
Calidad es revisar que los datos estén bien antes de usarlos, como un control sanitario. Observabilidad es tener alarmas si algo falla. Gobierno es decidir quién puede ver qué. El linaje es saber de dónde viene cada dato, como la trazabilidad de un alimento.

### Explicación completa
Calidad: validar datos automáticamente (Great Expectations, tests de dbt: no nulos, únicos, rangos). Observabilidad: monitorear frescura, volumen y esquema. Gobierno: quién puede ver qué (permisos), catálogo y linaje (de dónde viene cada dato). DataOps aplica prácticas de DevOps a los datos. Optimizar costos: particionar, comprimir y consultar solo las columnas necesarias.


### Ejemplo

```
Un test que falla si la tabla de ventas de hoy tiene 0 filas evita mostrar un dashboard vacío al gerente.
```

### Pregunta de práctica
Saber de qué tablas de origen proviene un indicador del dashboard se llama:
- A) Linaje de datos
- B) Normalización
- C) Indexación
- D) Scraping

<details><summary>Ver respuesta</summary>

**A**. Data lineage.

</details>
