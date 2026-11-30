**Matemáticas · B**

# B.15 · Factorización V: cubos, suma y diferencia de cubos y Ruffini

### Idea intuitiva
La suma o diferencia de cubos tiene su propia receta, como el cuadrado pero con cubos (cajas de 3 dimensiones). Cuando nada funciona, prueba números: si al reemplazar $x = 1$ el polinomio da 0, entonces (x $- 1$) es uno de sus factores, y Ruffini te da el resto.

### Desarrollo
**Fórmulas.**

$$a^3\pm3a^2b+3ab^2\pm b^3=(a\pm b)^3,\qquad a^3+b^3=(a+b)(a^2-ab+b^2),\qquad a^3-b^3=(a-b)(a^2+ab+b^2).$$

Para potencias impares: $a^5+b^5=(a+b)(a^4-a^3b+a^2b^2-ab^3+b^4)$.

**Método de evaluación.** Para un polinomio $P$ de grado mayor, las raíces enteras son divisores del término independiente (teorema de las raíces racionales). Se prueba $P(a)=0$ y se divide por Ruffini.

**Ejemplo resuelto.** $8x^3-27=(2x)^3-3^3=(2x-3)(4x^2+6x+9)$. Y $x^3-6x^2+11x-6$: $P(1)=0$, $P(2)=0$, $P(3)=0$, luego $=(x-1)(x-2)(x-3)$.

### Resultados y fórmulas

$$\displaystyle a^{3} + b^{3} = (a + b)(a^{2} - ab + b^{2})$$

$$\displaystyle a^{3} - b^{3} = (a - b)(a^{2} + ab + b^{2})$$

$$\displaystyle a^{5} + b^{5} = (a + b)(a^{4} - a^{3}b + a^{2}b^{2} - ab^{3} + b^{4})$$


### Otro ejemplo

$$\displaystyle 8x^{3} - 27 = (2x - 3)(4x^{2} + 6x + 9)$$

x³ − 6x² + 11x − 6: probando x = 1, 2, 3 → (x − 1)(x − 2)(x − 3).

### Ejercicios propuestos
1. Factoriza $x^{3} + 64$.
2. Factoriza $a^{3} - 3a^{2} + 3a - 1$.
3. Factoriza $x^{3} + 2x^{2} - x - 2$.

<details><summary>Ver respuestas</summary>

1. (x $+ 4)(x^{2} - 4x + 16)$)
2. (a − 1)³
3. (x − 1)(x + 1)(x + 2)

</details>

### Problema de autoevaluación
Factoriza $27a^{3} + 1$
- A) (3a $+ 1)(9a^{2} - 3a + 1)$)
- B) (3a + 1)³
- C) (3a $- 1)(9a^{2} + 3a + 1)$)
- D) (27a $+ 1)(a^{2} + 1)$)

<details><summary>Ver respuesta</summary>

**A**. Suma de cubos con 3a y 1.

</details>
