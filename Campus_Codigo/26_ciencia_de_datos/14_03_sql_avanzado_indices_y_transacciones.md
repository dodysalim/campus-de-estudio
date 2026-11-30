**Ciencia de Datos · 14**

# 14.3 · SQL avanzado, índices y transacciones

### Explicado fácil
Un índice es como el índice de un libro: encuentras la página sin leer todo. Una transacción es un «todo o nada»: en una transferencia bancaria, o se descuenta de una cuenta y se suma en la otra, o no pasa nada. Nunca a medias.

### Explicación completa
Un índice acelera búsquedas (como el índice de un libro) pero hace más lentas las escrituras. Una transacción agrupa operaciones con propiedades ACID: Atomicidad (todo o nada), Consistencia, Aislamiento y Durabilidad. EXPLAIN muestra cómo ejecuta la consulta el motor.

### Fórmulas y reglas

- BEGIN; ... COMMIT; / ROLLBACK;
- CREATE INDEX idx ON tabla(col);


### Ejemplo

```
Transferencia bancaria: restar de una cuenta y sumar a otra en una transacción; si falla una parte, se revierte todo.
```

### Pregunta de práctica
La propiedad ACID que garantiza 'todo o nada' es la:
- A) Consistencia
- B) Atomicidad
- C) Durabilidad
- D) Aislamiento

<details><summary>Ver respuesta</summary>

**B**. Atomicidad.

</details>
