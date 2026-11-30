**Ciencia de Datos · 15**

# 15.5 · KNN y máquinas de soporte vectorial

### Explicado fácil
KNN clasifica mirando a los vecinos: «dime con quién andas y te diré quién eres». Si tus 5 vecinos más cercanos son manzanas, probablemente eres una manzana. SVM dibuja la línea que separa dos grupos dejando el mayor espacio posible entre ellos.

### Explicación completa
KNN clasifica un punto según la mayoría de sus k vecinos más cercanos; requiere escalar los datos. SVM busca la frontera (hiperplano) con el mayor margen entre clases; con kernels separa datos no lineales.

### Fórmulas y reglas

- Distancia euclidiana d = √Σ(xᵢ − yᵢ)²


### Ejemplo

```
Con k = 3, si 2 de los 3 vecinos son «gato», el punto nuevo se clasifica como «gato».
```

### Pregunta de práctica
¿Por qué hay que escalar las variables antes de usar KNN?
- A) Porque es más bonito
- B) Porque las distancias se dominan por las variables con valores grandes
- C) No hace falta
- D) Para tener más filas

<details><summary>Ver respuesta</summary>

**B**. Ingresos en miles ahogarían a la edad en decenas.

</details>
