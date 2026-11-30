**Matemáticas · A**

# A.9 · Números primos y descomposición en factores

### Idea intuitiva
Los números primos son como los ladrillos básicos: no se pueden partir en piezas más pequeñas (solo entre 1 y sí mismos). Todos los demás números se construyen multiplicando primos: $12 = 2 \cdot 2 \cdot 3$, como una pared hecha de esos ladrillos.

### Desarrollo
**Definición.** Un natural $p>1$ es **primo** si solo tiene dos divisores: $1$ y $p$. Si tiene más, es **compuesto**.

**Teorema fundamental de la aritmética.** Todo natural $n>1$ se escribe de forma **única** (salvo el orden) como producto de primos:

$$n=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_k^{\alpha_k}.$$

**Consecuencia: contar divisores.** Cada divisor se forma eligiendo para cada primo un exponente entre $0$ y $\alpha_i$:

$$d(n)=(\alpha_1+1)(\alpha_2+1)\cdots(\alpha_k+1).$$

**Ejemplo resuelto.** $360=2^3\cdot3^2\cdot5$, por lo que $d(360)=(3+1)(2+1)(1+1)=24$ divisores.

**Criba de Eratóstenes.** Para hallar los primos hasta $N$ basta tachar los múltiplos de los primos $\le\sqrt N$. Por eso, para probar si $n$ es primo, solo se divide entre primos $p\le\sqrt n$.

### Resultados y fórmulas

$$\displaystyle N = p_{1}^{a}$$

$$\displaystyle p_{2}^{b}$$

$$\displaystyle ... \Rightarrow \text{número de divisores } = (a + 1)(b + 1)...$$


### Otro ejemplo

$$\displaystyle 360 = 2^{3} \cdot 3^{2} \cdot 5$$

Tiene (3 + 1)(2 + 1)(1 + 1) = 24 divisores.

### Ejercicios propuestos
1. Descompón 1 260 en factores primos.
2. ¿Es 91 primo?
3. ¿Cuántos primos hay entre 1 y 30?

<details><summary>Ver respuestas</summary>

1. $2^{2} \cdot 3^{2} \cdot 5 \cdot 7$
2. No: 91 = 7·13
3. 10

</details>

### Problema de autoevaluación
¿Cuántos divisores tiene $72 = 2^{3} \cdot 3^{2}$?
- A) 6
- B) 9
- C) 12
- D) 72

<details><summary>Ver respuesta</summary>

**C**. (3 + 1)(2 + 1) = 12.

</details>
