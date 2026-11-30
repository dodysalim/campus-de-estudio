**Matemáticas · 7**

# 7.1 · Matrices: concepto, tipos e igualdad

### Idea intuitiva
Una matriz es una tabla de números en filas y columnas, como una hoja de cálculo o la cartelera de notas de un curso. Una matriz $3 \times 4$ tiene 3 filas y 4 columnas. La transpuesta voltea la tabla: las filas se vuelven columnas.

### Desarrollo
**Definición.** Una **matriz** $m\times n$ es un arreglo rectangular de números con $m$ filas y $n$ columnas; $a_{ij}$ es el elemento de la fila $i$ y columna $j$. Tipos: cuadrada ($m=n$), fila, columna, nula, diagonal, **identidad** $I$ (unos en la diagonal), triangular y simétrica ($A=A^{\top}$). Dos matrices son iguales si tienen el mismo tamaño y los mismos elementos. La **transpuesta** cumple $(A^\top)_{ij}=a_{ji}$.

**Ejemplo resuelto.**

$$A=\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}\ (2\times3),\quad a_{23}=6,\quad A^{\top}=\begin{pmatrix}1&4\\2&5\\3&6\end{pmatrix}.$$

### Resultados y fórmulas

$$\displaystyle a_{ij} = \text{elemento de la fila } i, \text{columna } j$$

$$\displaystyle \text{Transpuesta:}\ \left(A^{\top }\right)_{ij} = a_{ji}$$


### Otro ejemplo

A = [[1, 2, 3], [4, 5, 6]] es $2 \times 3$;

$$\displaystyle a_{23} = 6$$

Aᵀ = [[1, 4], [2, 5], [3, 6]].

### Problema de autoevaluación
Si A es una matriz $3 \times 4$, ¿cuál es el tamaño de Aᵀ?
- A) $3 \times 4$
- B) $4 \times 3$
- C) $3 \times 3$
- D) $4 \times 4$

<details><summary>Ver respuesta</summary>

**B**. La transpuesta intercambia filas y columnas.

</details>
