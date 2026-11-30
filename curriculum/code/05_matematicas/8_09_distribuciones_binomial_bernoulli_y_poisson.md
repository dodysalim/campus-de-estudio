**Matemáticas · 8**

# 8.9 · Distribuciones binomial, Bernoulli y Poisson

### Idea intuitiva
Binomial: cuántos éxitos hay en varios intentos, como cuántas caras salen en 10 lanzamientos de moneda. Poisson: cuántos eventos pasan en un tiempo, como cuántos clientes llegan a una tienda por hora.

### Desarrollo
**Distribuciones.** *Bernoulli:* un ensayo con éxito (prob. $p$) o fracaso. *Binomial* $B(n,p)$: número de éxitos en $n$ ensayos independientes. *Poisson* $(\lambda)$: número de eventos en un intervalo con tasa media $\lambda$.

$$P(X=k)=\binom nk p^k(1-p)^{n-k},\ \ E=np,\ \operatorname{Var}=np(1-p);\qquad P(X=k)=\frac{\lambda^ke^{-\lambda}}{k!},\ \ E=\operatorname{Var}=\lambda .$$

**Ejemplo resuelto.** $4$ lanzamientos de moneda, $P(2\text{ caras})=\binom42(0{,}5)^4=\frac6{16}=0{,}375$.

### Resultados y fórmulas

$$\displaystyle \text{Binomial:}\ P(X = k) = C(n,k) \cdot p^{k} \cdot \left(1 - p\right)^{n-k}, E = np, \operatorname{Var} = np(1 - p)$$

$$\displaystyle \text{Poisson:}\ P(X = k) = \frac{\lambda ^{k}e^{- \lambda}}{k!}, E = \operatorname{Var} = \lambda$$


### Otro ejemplo

Se lanza una moneda 4 veces: P(2 caras) = C(4,2)·0,5⁴ = 6/16 = 0,375.

### Problema de autoevaluación
Un examen tiene 10 preguntas con 4 opciones. Si respondes al azar, ¿cuántas aciertas en promedio?
- A) 2
- B) 2,5
- C) 4
- D) 5

<details><summary>Ver respuesta</summary>

**B**. E = np = 10·0,25 = 2,5.

</details>
