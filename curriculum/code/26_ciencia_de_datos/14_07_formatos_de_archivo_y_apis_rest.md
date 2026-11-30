**Ciencia de Datos · 14**

# 14.7 · Formatos de archivo y APIs REST

### Explicado fácil
Los formatos son envases: CSV es una lista simple, JSON es una caja con cajitas adentro, Parquet es un envase al vacío comprimido y rápido. Una API es el mesero de un restaurante: le pides algo (GET) y te trae los datos de la cocina.

### Explicación completa
CSV: texto simple. JSON: anidado, usado en APIs. Parquet: columnar y comprimido, muy rápido para análisis. Avro: por filas con esquema, bueno para streaming. Una API REST expone datos por HTTP: GET (leer), POST (crear), PUT/PATCH (actualizar), DELETE (borrar); responde con códigos (200 OK, 404 no encontrado, 500 error del servidor).

### Fórmulas y reglas

- requests.get(url).json()


### Ejemplo

```
GET https://api.tienda.com/productos?categoria=libros devuelve una lista en JSON.
```

### Pregunta de práctica
¿Qué formato es columnar y comprimido, ideal para consultas analíticas?
- A) CSV
- B) JSON
- C) Parquet
- D) TXT

<details><summary>Ver respuesta</summary>

**C**. Parquet.

</details>
