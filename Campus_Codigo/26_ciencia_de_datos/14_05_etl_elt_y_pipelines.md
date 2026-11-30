**Ciencia de Datos · 14**

# 14.5 · ETL, ELT y pipelines

### Explicado fácil
ETL es como una cocina de restaurante: Extraer (traer los ingredientes del mercado), Transformar (lavar, cortar, cocinar) y Cargar (servir en la mesa). Un pipeline es la línea de producción que hace esto automáticamente todos los días.

### Explicación completa
ETL: Extraer → Transformar → Cargar (transforma antes de guardar). ELT: Extraer → Cargar → Transformar dentro del warehouse (común en la nube, con dbt). Un pipeline encadena estas etapas y se programa para correr automáticamente.


### Ejemplo

```
Cada noche: extraer pedidos de la base de la tienda, limpiar y agregar por día, cargar al warehouse.
```

### Pregunta de práctica
En ELT, la transformación ocurre:
- A) Antes de extraer
- B) Antes de cargar
- C) Dentro del destino después de cargar
- D) Nunca

<details><summary>Ver respuesta</summary>

**C**. Se aprovecha la potencia del warehouse.

</details>
