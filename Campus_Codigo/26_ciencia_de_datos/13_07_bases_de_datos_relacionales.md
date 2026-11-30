**Ciencia de Datos · 13**

# 13.7 · Bases de datos relacionales

### Explicado fácil
Una base de datos relacional son varias tablas conectadas, como fichas de una biblioteca: una de libros, otra de socios y otra de préstamos. La clave primaria es como la cédula de cada fila; la foránea es la referencia a otra tabla.

### Explicación completa
Organizan datos en tablas relacionadas. Clave primaria (PK): identifica cada fila de forma única. Clave foránea (FK): referencia la PK de otra tabla. Relaciones: 1 a 1, 1 a muchos, muchos a muchos (con tabla intermedia).


### Ejemplo

```
Tabla clientes (id PK) y pedidos (id PK, cliente_id FK): un cliente tiene muchos pedidos.
```

### Pregunta de práctica
La columna que identifica de forma única cada fila de una tabla es la:
- A) Clave foránea
- B) Clave primaria
- C) Índice secundario
- D) Vista

<details><summary>Ver respuesta</summary>

**B**. Primary key.

</details>
