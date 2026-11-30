**Ciencia de Datos · 12**

# 12.9 · Complejidad algorítmica y notación Big O

### Explicado fácil
Big O mide cuánto más tarda un programa cuando los datos crecen. Buscar un nombre leyendo toda la lista es O(n): el doble de nombres, el doble de tiempo. Buscar en un diccionario de papel abriendo por la mitad es O(log n): aunque haya un millón de palabras, en unos 20 pasos llegas.

### Explicación completa
Big O describe cómo crece el tiempo de un algoritmo según el tamaño de la entrada n. O(1) constante, O(log n) logarítmico (búsqueda binaria), O(n) lineal, O(n log n) (buenos ordenamientos), O(n²) cuadrático (bucles anidados), O(2ⁿ) exponencial.

### Fórmulas y reglas

$$\displaystyle O(1) < O(\log n) < O(n) < O(n \log n) < O(n^{2}) < O(2^{n})$$


### Ejemplo

```
Buscar en una lista sin orden: O(n). Búsqueda binaria en lista ordenada: O(log n); en 1 millón de datos, unos 20 pasos.
```

### Pregunta de práctica
Dos bucles for anidados que recorren n elementos cada uno tienen complejidad:
- A) O(n)
- B) O(2n)
- C) O(n²)
- D) O(log n)

<details><summary>Ver respuesta</summary>

**C**. n·n = n².

</details>
