**Ciencia de Datos · 14**

# 14.4 · Bases de datos NoSQL

### Explicado fácil
Las bases NoSQL son para datos que no caben bien en tablas: un carrito de compras con productos variables, millones de lecturas por segundo o redes de relaciones. Hay de documentos, de clave-valor, de columnas y de grafos.

### Explicación completa
Alternativas a las relacionales para datos flexibles o enormes. Documentos (MongoDB, JSON), clave-valor (Redis, caché), columnares (Cassandra), grafos (Neo4j, relaciones). Teorema CAP: un sistema distribuido no puede garantizar a la vez consistencia, disponibilidad y tolerancia a particiones.


### Ejemplo

```
Un carrito de compras con productos variables cabe bien en un documento MongoDB.
```

### Pregunta de práctica
¿Qué tipo de base de datos es ideal para modelar una red social de amigos?
- A) Clave-valor
- B) De grafos
- C) Hoja de cálculo
- D) Columnar

<details><summary>Ver respuesta</summary>

**B**. Las relaciones son el centro del problema.

</details>
