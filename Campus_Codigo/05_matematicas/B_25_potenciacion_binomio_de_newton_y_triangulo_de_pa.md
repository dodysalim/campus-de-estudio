**Matemáticas · B**

# B.25 · Potenciación, binomio de Newton y triángulo de Pascal

### Idea intuitiva
El triángulo de Pascal es una pirámide de números donde cada uno es la suma de los dos de arriba. Sus filas dan los números que aparecen al desarrollar (a + b)². (a + b)³ y así sucesivamente, sin tener que multiplicar todo a mano.

### Desarrollo
**Teorema del binomio.**

$$(a+b)^n=\sum_{k=0}^{n}\binom nk a^{\,n-k}b^{\,k},\qquad \binom nk=\frac{n!}{k!\,(n-k)!}.$$

Los coeficientes son las filas del **triángulo de Pascal**: cada número es la suma de los dos que tiene encima ($1,4,6,4,1$ para $n=4$). El término general es $T_{k+1}=\binom nk a^{n-k}b^k$.

**Ejemplo resuelto.**

$$(x+2)^4=x^4+4x^3\cdot2+6x^2\cdot4+4x\cdot8+16=x^4+8x^3+24x^2+32x+16 .$$

**Comprobación.** Con $x=1$: $3^4=81$ y $1+8+24+32+16=81$ ✓.

### Resultados y fórmulas

$$\displaystyle \left(a + b\right)^{n} = \sum C(n,k)a^{n-k}b^{k}$$
$$\displaystyle \text{Término general:}\ T(k + 1) = C(n,k) \cdot a^{n-k} \cdot b^{k}$$
- Fila 4 de Pascal: 1 4 6 4 1


### Otro ejemplo

$$\displaystyle \left(x + 2\right)^{4} = x^{4} + 4x^{3} \cdot 2 + 6x^{2} \cdot 4 + 4x \cdot 8 + 16 = x^{4} + 8x^{3} + 24x^{2} + 32x + 16$$

### Ejercicios propuestos
1. Calcula $\left(- 2a^{2}b\right)^{3}$.
2. Desarrolla (x − 1)⁴.
3. Escribe la fila 6 del triángulo de Pascal.

<details><summary>Ver respuestas</summary>

1. $- 8a^{6}b^{3}$
2. $x^{4} - 4x^{3} + 6x^{2} - 4x + 1$
3. 1 6 15 20 15 6 1

</details>

### Problema de autoevaluación
¿Cuál es el tercer término del desarrollo de (a + b)⁵?
- A) $5a^{4}b$
- B) $10a^{3}b^{2}$
- C) $10a^{2}b^{3}$
- D) $a^{3}b^{2}$

<details><summary>Ver respuesta</summary>

**B**. $C(5{,}2)a^{3}b^{2} = 10a^{3}b^{2}$.

</details>
