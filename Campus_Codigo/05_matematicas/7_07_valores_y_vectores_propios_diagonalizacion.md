**Matemáticas · 7**

# 7.7 · Valores y vectores propios, diagonalización

### Idea intuitiva
Al multiplicar una matriz por la mayoría de vectores, estos giran y cambian. Los vectores propios son especiales: solo se estiran o encogen, sin girar. El valor propio dice cuánto se estiran. Google los usó para ordenar páginas web.

### Desarrollo
**Definición.** Un **vector propio** $\mathbf v\neq\mathbf0$ de $A$ solo cambia de tamaño al multiplicarlo: $A\mathbf v=\lambda\mathbf v$, donde $\lambda$ es el **valor propio**. Se hallan resolviendo

$$\det(A-\lambda I)=0 .$$

**Diagonalización.** Si hay una base de vectores propios, $A=PDP^{-1}$ con $D$ diagonal. Es la base del análisis de componentes principales (PCA) y de PageRank.

**Ejemplo resuelto.** $A=\begin{pmatrix}2&0\\0&3\end{pmatrix}$: valores propios $2$ y $3$, con vectores propios $(1,0)$ y $(0,1)$. Otro: $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ tiene $\det(A-\lambda I)=(1-\lambda)^2-4=0\Rightarrow\lambda=3,\,-1$.

### Resultados y fórmulas

$$\displaystyle \det\left(A - \lambda I\right) = 0$$

$$\displaystyle A \cdot v = \lambda v$$


### Otro ejemplo

A = [[2, 0], [0, 3]]: valores propios 2 y 3, vectores (1, 0) y (0, 1).

### Problema de autoevaluación
¿Cuáles son los valores propios de [[4, 1], [0, 2]]?
- A) 4 y 1
- B) 4 y 2
- C) 1 y 2
- D) 0 y 4

<details><summary>Ver respuesta</summary>

**B**. Es triangular: los valores propios son los de la diagonal.

</details>
