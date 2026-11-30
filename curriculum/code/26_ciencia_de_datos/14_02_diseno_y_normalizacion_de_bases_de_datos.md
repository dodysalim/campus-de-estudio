**Ciencia de Datos · 14**

# 14.2 · Diseño y normalización de bases de datos

### Explicado fácil
Normalizar es ordenar la información para no repetirla: en vez de escribir la dirección del cliente en cada pedido, la guardas una vez en la tabla de clientes. Si se muda, la cambias en un solo lugar.

### Explicación completa
Normalizar elimina redundancias. 1FN: valores atómicos (una celda, un valor). 2FN: 1FN + cada atributo depende de toda la clave. 3FN: 2FN + sin dependencias transitivas (un atributo no clave no depende de otro no clave). Para análisis a veces se desnormaliza por velocidad.


### Ejemplo

```
Tabla pedidos con «ciudad_cliente» repetida en cada pedido: mueve la ciudad a la tabla clientes (3FN).
```

### Pregunta de práctica
Una celda con «rojo, azul, verde» viola la:
- A) 1FN
- B) 2FN
- C) 3FN
- D) Ninguna

<details><summary>Ver respuesta</summary>

**A**. No es un valor atómico.

</details>
