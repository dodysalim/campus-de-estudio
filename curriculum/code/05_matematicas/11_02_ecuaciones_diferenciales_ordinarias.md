**Matemáticas · 11**

# 11.2 · Ecuaciones diferenciales ordinarias

### Idea intuitiva
Una ecuación diferencial describe cómo cambia algo. «La población crece en proporción a cuántos hay» es una; su solución dice cuántos habrá en cualquier momento. Es como conocer la velocidad en cada instante y querer saber dónde estarás.

### Desarrollo
**Definición.** Una **ecuación diferencial ordinaria** relaciona una función con sus derivadas. Dos modelos básicos: $\dfrac{dy}{dt}=ky$ (crecimiento o decaimiento) y $y''+\omega^2y=0$ (oscilaciones). Métodos: separación de variables $\int\frac{dy}{g(y)}=\int f(t)\,dt$, factor integrante y ecuación característica.

$$\frac{dy}{dt}=ky\ \Rightarrow\ y=y_0e^{kt}.$$

**Ejemplo (enfriamiento de Newton).** $\dfrac{dT}{dt}=-k(T-T_{\text{amb}})$: la solución es $T=T_{\text{amb}}+(T_0-T_{\text{amb}})e^{-kt}$; un café se enfría exponencialmente hacia la temperatura ambiente.

### Resultados y fórmulas

$$\displaystyle \frac{dy}{dt} = ky \Rightarrow \text{y } = y_{0}e^{kt}$$

$$\displaystyle \text{Separables:}\ \frac{\int dy}{g(y)} = \int f(t)dt$$


### Otro ejemplo

Enfriamiento de Newton: dT/dt = −k(T − T_amb).

Un café se enfría exponencialmente hacia la temperatura ambiente.

### Problema de autoevaluación
¿Cuál es la solución de dy/dt $= 3y$ con y(0) = 2?
- A) y $= 3e^{2t}$
- B) y $= 2e^{3t}$
- C) y $= 2 + 3t$
- D) y $= e^{3t}$

<details><summary>Ver respuesta</summary>

**B**. y $= y_{0}e^{kt} = 2e^{3t}$.

</details>
