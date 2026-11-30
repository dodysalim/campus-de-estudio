**Ciencia de Datos · 12**

# 12.5 · Listas, tuplas, conjuntos y diccionarios

### Explicado fácil
Lista: una fila de frutas que puedes cambiar. Tupla: una fila que ya no se puede modificar. Conjunto: una bolsa sin repetidos. Diccionario: una agenda donde buscas por nombre (clave) y obtienes el teléfono (valor).

### Explicación completa
Lista [ ]: ordenada y modificable. Tupla ( ): ordenada e inmutable. Conjunto { }: sin orden ni repetidos. Diccionario {clave: valor}: busca valores por clave muy rápido.

### Fórmulas y reglas

- lista[0] primer elemento
- lista[-1] último
- lista[1:3] rebanada
- dic["clave"]


### Ejemplo

```
notas = {"Ana": 9, "Luis": 7}; notas["Ana"] → 9. set([1, 1, 2]) → {1, 2}.
```

### Pregunta de práctica
¿Qué estructura usarías para eliminar elementos duplicados de una lista?
- A) Tupla
- B) Diccionario
- C) Conjunto (set)
- D) String

<details><summary>Ver respuesta</summary>

**C**. Un set no permite repetidos.

</details>
