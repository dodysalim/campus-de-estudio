**Ciencia de Datos · 13**

# 13.13 · Modelado dimensional: esquema estrella

### Explicado fácil
El esquema estrella organiza los datos como una estrella: en el centro, la tabla de hechos con lo que se mide (ventas); en las puntas, las tablas que dan contexto (cuándo, qué producto, qué cliente, qué tienda).

### Explicación completa
En un data warehouse, la tabla de hechos guarda eventos medibles (ventas, cantidades) y las tablas de dimensiones dan contexto (fecha, producto, cliente, tienda). El esquema estrella pone la tabla de hechos al centro rodeada de dimensiones.


### Ejemplo

```
Hecho Ventas (fecha_id, producto_id, cliente_id, cantidad, monto) + dimensiones Fecha, Producto, Cliente.
```

### Pregunta de práctica
En un esquema estrella, la tabla que contiene los montos de venta es la tabla de:
- A) Dimensiones
- B) Hechos
- C) Catálogos
- D) Logs

<details><summary>Ver respuesta</summary>

**B**. Los hechos guardan las medidas numéricas.

</details>
