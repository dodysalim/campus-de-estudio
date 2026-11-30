**Matemáticas · 6**

# 6.12 · Aplicaciones físicas e integración numérica

### Idea intuitiva
Si conoces la velocidad en cada momento, integrando sabes cuánto recorriste, como sumar todos los pequeños tramos de un viaje. Cuando la integral no se puede calcular exacto, se aproxima con trapecios o rectángulos pequeños.

### Desarrollo
**Aplicaciones.** La integral de la velocidad es el desplazamiento; la de la aceleración, la velocidad; el trabajo de una fuerza variable es $W=\int F(x)\,dx$. Si no hay primitiva elemental, se usa **integración numérica**; regla del trapecio:

$$\int_a^bf\approx\frac h2\big[f(x_0)+2f(x_1)+\cdots+2f(x_{n-1})+f(x_n)\big],\qquad h=\frac{b-a}n .$$

**Ejemplo resuelto.** $v(t)=3t^2$ m/s: distancia en $[0,2]$ s $=\int_0^23t^2dt=\big[t^3\big]_0^2=8$ m.

### Resultados y fórmulas

- Trapecio: ∫ₐᵇ f ≈ (h/2)[f(x₀) + 2f(x₁) + ... + 2f(xₙ₋₁) + f(xₙ)], h = (b − a)/n


### Otro ejemplo

v(t) = 3t² m/s: distancia de 0 a 2 s = ∫₀² 3t²dt = 8 m.

### Problema de autoevaluación
Si la velocidad es $v(t) = 4t$ (m/s), ¿cuál es la distancia recorrida de $t = 0$ a t = 3?
- A) 12 m
- B) 18 m
- C) 36 m
- D) 9 m

<details><summary>Ver respuesta</summary>

**B**. $\int _{0}^{3} 4t dt = 2t^{2} |_{0}^{3} = 18 m$.

</details>
