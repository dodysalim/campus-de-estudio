**Matemáticas · 6**

# 6.10 · Métodos de integración

### Idea intuitiva
Hay técnicas para integrales difíciles. Sustitución: le das un nombre más simple a una parte que se repite. Por partes: para productos, como polinomio por exponencial; es la regla del producto de las derivadas al revés.

### Desarrollo
**Métodos.** *Sustitución:* $\int f(g(x))g'(x)dx=\int f(u)\,du$ con $u=g(x)$. *Por partes:* $\int u\,dv=uv-\int v\,du$ (regla ILATE para elegir $u$: Inversa, Logarítmica, Algebraica, Trigonométrica, Exponencial).

**Ejemplo resuelto (sustitución).** $\int2x(x^2+1)^5dx$, con $u=x^2+1$, $du=2x\,dx$: $\int u^5du=\dfrac{(x^2+1)^6}6+C$.

**Ejemplo resuelto (por partes).** $\int xe^x dx$ con $u=x$, $dv=e^xdx$: $=xe^x-\int e^xdx=xe^x-e^x+C$.

### Resultados y fórmulas

$$\displaystyle \text{Sustitución:}\ \int f(g(x))g'(x)dx = \int f(u)du$$

$$\displaystyle \text{Por partes:}\ \int u dv = uv - \int v du (\mathrm{ILATE} \text{para elegir } u)$$


### Otro ejemplo

$$\displaystyle \int 2x\left(x^{2} + 1\right)^{5}dx, \text{con } u = x^{2} + 1: \int u^{5}du = \frac{\left(x^{2} + 1\right)^{6}}{6} + C$$

$$\displaystyle \int x \cdot e^{x}dx = x \cdot e^{x} - e^{x} + C$$

### Problema de autoevaluación
Para $\int x \cdot \cos\left(x\right)dx$ el método más adecuado es:
- A) Sustitución
- B) Por partes
- C) Descomposición
- D) Fracciones parciales

<details><summary>Ver respuesta</summary>

**B**. Es producto de polinomio por trigonométrica: u = x, dv = cos x dx.

</details>
