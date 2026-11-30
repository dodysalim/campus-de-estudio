**Ciencia de Datos · 12**

# 12.11 · Búsqueda y ordenamiento

### Explicado fácil
Buscar en una lista ordenada es como el juego «adivina el número»: preguntas por el del medio y descartas la mitad cada vez. Ordenar es como acomodar cartas en la mano; hay métodos lentos (comparar todas con todas) y métodos inteligentes (dividir en montones y luego unir).

### Explicación completa
Búsqueda lineal O(n); binaria O(log n) sobre datos ordenados. Ordenamientos: burbuja O(n²), selección O(n²), inserción O(n²), merge sort O(n log n), quicksort O(n log n) en promedio.

### Fórmulas y reglas

- Búsqueda binaria: compara con el centro y descarta la mitad


### Ejemplo

```
Buscar 7 en [1, 3, 5, 7, 9, 11]: centro 5 → derecha [7, 9, 11]; centro 9 → izquierda [7] ✓.
```

### Pregunta de práctica
¿Qué requisito necesita la búsqueda binaria?
- A) Lista con números positivos
- B) Lista ordenada
- C) Lista pequeña
- D) Lista con duplicados

<details><summary>Ver respuesta</summary>

**B**. Solo funciona sobre datos ordenados.

</details>
