**Ciencia de Datos · 14**

# 14.9 · Procesamiento por lotes, streaming y Spark

### Explicado fácil
Por lotes es lavar la ropa una vez por semana; en streaming, lavar cada prenda apenas se ensucia. Spark reparte un trabajo enorme entre muchas computadoras, como dividir la cosecha de un campo grande entre muchos trabajadores.

### Explicación completa
Lotes (batch): procesa bloques de datos cada cierto tiempo (cada noche). Streaming: procesa eventos en tiempo real (Kafka, Spark Streaming). Apache Spark distribuye el procesamiento en muchas máquinas para manejar terabytes.


### Ejemplo

```
Detección de fraude con tarjeta: streaming (segundos). Reporte mensual de ventas: batch.
```

### Pregunta de práctica
Para detectar fraudes con tarjeta en segundos se necesita procesamiento:
- A) Por lotes mensual
- B) En streaming
- C) Manual
- D) En Excel

<details><summary>Ver respuesta</summary>

**B**. Tiempo real.

</details>
