**Matemáticas · 7**

# 7.3 · Matriz identidad, inversa y Gauss-Jordan

### Idea intuitiva
La matriz identidad es como el número 1: multiplicar por ella no cambia nada. La inversa es como dividir: deshace lo que hizo la matriz. No todas tienen inversa, igual que no se puede dividir entre cero.

### Desarrollo
**Definición.** La **inversa** $A^{-1}$ cumple $AA^{-1}=A^{-1}A=I$ y existe solo si $\det A\neq0$. Para $2\times2$:

$$A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\Rightarrow A^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.$$

**Gauss–Jordan.** Se forma $[A\,|\,I]$ y, con operaciones elementales de fila, se llega a $[I\,|\,A^{-1}]$.

**Ejemplo resuelto.** $A=\begin{pmatrix}2&1\\5&3\end{pmatrix}$: $\det A=6-5=1$, así que $A^{-1}=\begin{pmatrix}3&-1\\-5&2\end{pmatrix}$. Comprobación: la primera fila de $AA^{-1}$ es $(2\cdot3+1\cdot(-5),\ 2(-1)+1\cdot2)=(1,0)$ ✓.

### Resultados y fórmulas

- Para 2×2: A = [[a, b], [c, d]] ⇒ A⁻¹ = (1/(ad − bc))·[[d, −b], [−c, a]]


### Otro ejemplo

A = [[2, 1], [5, 3]]: det = 6 − 5 = 1 ⇒ A⁻¹ = [[3, −1], [−5, 2]].

### Problema de autoevaluación
¿Tiene inversa A = [[2, 4], [1, 2]]?
- A) Sí
- B) No, porque det(A) $= 0$
- C) Sí, es la identidad
- D) Solo si se transpone

<details><summary>Ver respuesta</summary>

**B**. det $= 2 \cdot 2 - 4 \cdot 1 = 0$.

</details>
