**Matemáticas · 4**

# 4.4 · Series, binomio de Newton y recurrencias

### Idea intuitiva
Una serie es la suma de una sucesión. El binomio de Newton desarrolla (a + b)ⁿ sin multiplicar a mano usando el triángulo de Pascal. Una recurrencia calcula cada término con los anteriores, como Fibonacci: 1, 1, 2, 3, 5, 8…

### Desarrollo
**Definiciones.** Una **serie** es la suma de los términos de una sucesión; **converge** si esa suma tiende a un número. Una **recurrencia** define cada término con los anteriores, como Fibonacci: $F_n=F_{n-1}+F_{n-2}$. El **binomio de Newton**:

$$(a+b)^n=\sum_{k=0}^{n}\binom nk a^{n-k}b^k .$$

**Ejemplo resuelto.** $(x+2)^3=x^3+3x^2\cdot2+3x\cdot4+8=x^3+6x^2+12x+8$.

### Resultados y fórmulas

$$\displaystyle \left(a + b\right)^{n} = \sum C(n,k) \cdot a^{n-k} \cdot b^{k}$$

$$\displaystyle \text{Término k+1:}\ C(n,k) \cdot a^{n-k} \cdot b^{k}$$


### Otro ejemplo

$$\displaystyle \left(x + 2\right)^{3} = x^{3} + 3 \cdot x^{2} \cdot 2 + 3 \cdot x \cdot 4 + 8 = x^{3} + 6x^{2} + 12x + 8$$

### Problema de autoevaluación
¿Cuál es el coeficiente de $x^{2}$ en (x + 1)⁵?
- A) 5
- B) 10
- C) 15
- D) 20

<details><summary>Ver respuesta</summary>

**B**. $C(5{,}3) \cdot x^{2} \cdot 1^{3} = 10x^{2}$.

</details>
