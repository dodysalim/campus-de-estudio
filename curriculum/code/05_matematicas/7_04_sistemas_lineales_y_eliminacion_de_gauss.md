**Matemáticas · 7**

# 7.4 · Sistemas lineales y eliminación de Gauss

### Idea intuitiva
Un sistema de ecuaciones se puede escribir como una tabla de coeficientes. La eliminación de Gauss va «limpiando» la tabla fila por fila hasta que se lee la solución, como ordenar un cajón poniendo cada cosa en su lugar.

### Desarrollo
**Definición.** Un sistema lineal se escribe $A\mathbf x=\mathbf b$. La **eliminación de Gauss** usa operaciones de fila (intercambiar, multiplicar una fila, sumar a una fila un múltiplo de otra) para llegar a una forma escalonada y resolver hacia atrás. Si $A$ es invertible, $\mathbf x=A^{-1}\mathbf b$.

**Ejemplo resuelto.** $x+y=3,\ 2x-y=0$:

$$\left(\begin{array}{cc|c}1&1&3\\2&-1&0\end{array}\right)\xrightarrow{F_2-2F_1}\left(\begin{array}{cc|c}1&1&3\\0&-3&-6\end{array}\right)\Rightarrow y=2,\ x=1 .$$

### Resultados y fórmulas

$$\displaystyle A \cdot x = b \Rightarrow x = A^{-1} \cdot b (\text{si } A \text{es invertible})$$


### Otro ejemplo

x + y $= 3$, 2x − y $= 0$: matriz aumentada [[1, 1 | 3], [2, −1 | 0]];

F2 − 2F1: [0, −3 | −6] ⇒ y = 2, x = 1.

### Problema de autoevaluación
En la eliminación de Gauss, ¿cuál NO es una operación de fila válida?
- A) Intercambiar dos filas
- B) Multiplicar una fila por 3
- C) Sumar a una fila el doble de otra
- D) Multiplicar una fila por 0

<details><summary>Ver respuesta</summary>

**D**. Multiplicar por 0 destruye información; el escalar debe ser distinto de cero.

</details>
