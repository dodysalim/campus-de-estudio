**Matemáticas · 7**

# 7.5 · Determinantes

### Idea intuitiva
El determinante es un número que resume una matriz cuadrada. Si es cero, la matriz «aplasta» el espacio y no se puede deshacer (no tiene inversa); en un sistema, significa que no hay una única solución.

### Desarrollo
**Definición.** El **determinante** asigna un número a una matriz cuadrada. Si $\det A=0$, $A$ no es invertible y el sistema no tiene solución única.

$$\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc,\qquad \det(AB)=\det A\cdot\det B,\qquad \text{Cramer: }x_i=\frac{\det A_i}{\det A}.$$

Para $3\times3$ se usa la regla de Sarrus o el desarrollo por cofactores.

**Ejemplo resuelto.** $\det\begin{pmatrix}3&2\\1&4\end{pmatrix}=12-2=10$. Geométricamente, $|\det|$ es el área del paralelogramo formado por las columnas.

### Resultados y fórmulas

- det[[a, b], [c, d]] = ad − bc
$$\displaystyle \det\left(AB\right) = \det\left(A\right) \cdot \det\left(B\right)$$
$$\displaystyle \text{Regla de Cramer:}\ x = \frac{\det\left(A_{x}\right)}{\det\left(A\right)}$$


### Otro ejemplo

det[[3, 2], [1, 4]] = 12 − 2 = 10.

### Problema de autoevaluación
¿Cuánto vale det[[5, 3], [2, 1]]?
- A) −1
- B) 1
- C) 11
- D) −11

<details><summary>Ver respuesta</summary>

**A**. $5 \cdot 1 - 3 \cdot 2 = - 1$.

</details>
