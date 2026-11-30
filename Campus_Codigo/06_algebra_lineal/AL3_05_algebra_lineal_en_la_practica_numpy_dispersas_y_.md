**Álgebra Lineal · AL3**

# AL3.5 · Álgebra lineal en la práctica: NumPy, dispersas y visión senior

### Idea intuitiva
En proyectos reales las matrices son enormes y casi vacías. Un senior sabe qué algoritmo y qué estructura usar para que el cálculo sea rápido y estable.

### Desarrollo
**Buenas prácticas numéricas.**

- No invertir matrices: resolver con `solve` o con factorizaciones.
- Aprovechar la estructura (simétrica, banda, dispersa): `scipy.sparse` y métodos iterativos (gradiente conjugado, GMRES) con precondicionadores.
- Vigilar el número de condición $\kappa(A)$ y la precisión (`float32` vs `float64`).
- En mínimos cuadrados mal condicionados, preferir QR o SVD en lugar de las ecuaciones normales (que elevan al cuadrado $\kappa$).
- Usar BLAS/LAPACK optimizados (NumPy ya lo hace) y GPU para matrices grandes; aproximaciones de bajo rango para datos masivos.

**Aplicaciones.** Aprendizaje automático (regresión, embeddings, factorización de matrices), gráficos 3D, elementos finitos, control, procesamiento de señales y criptografía.

#### 💬 Conversación de estudio: «Autovalores en acción»

**Ingeniera Valeria:** Un autovector es una dirección que la matriz solo estira o encoge: A v = λ v.

**Becario Tomás:** ¿Y eso para qué sirve?

**Valeria:** PCA: los autovectores de la matriz de covarianza son las direcciones de máxima varianza, y los autovalores dicen cuánta varianza hay en cada una.

**Tomás:** ¿Y la SVD?

**Valeria:** Descompone cualquier matriz en U Σ Vᵀ, aunque no sea cuadrada; se usa para compresión y recomendaciones. Y PageRank es el autovector dominante de una matriz de Markov.

**Tomás:** Todo sale del mismo lugar.

### Resultados y fórmulas

- no invertir: usar solve
- scipy.sparse
- gradiente conjugado
- κ(A)
- QR / SVD
- bajo rango
- GPU


### Otro ejemplo

Reglas de oro del álgebra lineal numérica:
1.

Resolver $Ax = b$ con solve / LU, no con inv(A)@b
2.

Si A es simétrica definida positiva → Cholesky
3.

Si A es dispersa (muchos ceros) → scipy.sparse
4.

Mínimos cuadrados mal condicionados → QR o SVD, no ecuaciones normales
5.

Revisar siempre cond(A) antes de confiar en una solución

### Ejercicios propuestos
1. ¿Qué librería maneja matrices dispersas?
2. ¿Cuándo preferir QR o SVD?
3. ¿Para qué sirven los precondicionadores?

<details><summary>Ver respuestas</summary>

1. scipy.sparse
2. En mínimos cuadrados mal condicionados
3. Para acelerar la convergencia de métodos iterativos

</details>

### Problema de autoevaluación
¿Cuál es la forma recomendada de resolver Ax = b?
- A) Con la regla de Cramer
- B) Calculando $A^{-1}$ siempre
- C) Con una factorización (solve), no calculando la inversa
- D) Con determinantes

<details><summary>Ver respuesta</summary>

**C**. Más rápida y estable.

</details>
