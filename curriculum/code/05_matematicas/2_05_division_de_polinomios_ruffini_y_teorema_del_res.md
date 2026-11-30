**Matemáticas · 2**

# 2.5 · División de polinomios, Ruffini y teorema del residuo

### Idea intuitiva
Ruffini es una forma rápida de dividir usando solo números. El teorema del residuo es un atajo: para saber qué sobra al dividir entre (x $- 2$), solo reemplaza x por 2. Si sale cero, se divide exacto.

### Desarrollo
**Teorema del residuo.** Al dividir $P(x)$ entre $(x-a)$:

$$P(x)=(x-a)\,Q(x)+R,\qquad R=P(a).$$

Si $R=0$, $(x-a)$ es factor de $P$. La **regla de Ruffini** realiza la división solo con coeficientes.

**Ejemplo resuelto.** $P(x)=x^3-2x^2-5x+6$ entre $(x-1)$, con $a=1$:

| | $1$ | $-2$ | $-5$ | $6$ |
|---|---|---|---|---|
| $a=1$ | | $1$ | $-1$ | $-6$ |
| | $1$ | $-1$ | $-6$ | $\mathbf{0}$ |

Cociente $x^2-x-6=(x-3)(x+2)$ y residuo $0$; por tanto $P(x)=(x-1)(x-3)(x+2)$.

### Resultados y fórmulas

$$\displaystyle P(x) = (x - a) \cdot Q(x) + R, \text{con } R = P(a)$$


### Otro ejemplo

P(x) = x³ − 2x² − 5x + 6 ÷ (x − 1): coeficientes 1, −2, −5, 6 → baja 1;

$$\displaystyle 1 \cdot 1 = 1 \to - 1$$

$$\displaystyle - 1 \cdot 1 = - 1 \to - 6$$

$$\displaystyle - 6 \cdot 1 = - 6 \to 0$$

Cociente x² − x − 6, residuo 0.

### Problema de autoevaluación
¿Cuál es el residuo de dividir $P(x) = 2x^{3} - x + 4$ entre (x + 2)?
- A) −10
- B) −14
- C) 18
- D) 2

<details><summary>Ver respuesta</summary>

**A**. P(−2) = 2(−8) $- (- 2) + 4 = - 16 + 2 + 4 = - 10$.

</details>
