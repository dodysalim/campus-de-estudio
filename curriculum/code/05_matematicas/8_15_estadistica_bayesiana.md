**Matemáticas · 8**

# 8.15 · Estadística bayesiana

### Idea intuitiva
El enfoque bayesiano es pensar como un detective: empiezas con una sospecha (prior), encuentras pistas (datos) y actualizas tu creencia (posterior). Cada pista nueva te acerca más a la verdad.

### Desarrollo
**Idea.** En estadística **bayesiana** el parámetro tiene una distribución que se actualiza con los datos:

$$\underbrace{P(\theta\mid\text{datos})}_{\text{posterior}}\ \propto\ \underbrace{P(\text{datos}\mid\theta)}_{\text{verosimilitud}}\ \cdot\ \underbrace{P(\theta)}_{\text{prior}}.$$

**Ejemplo.** Un filtro de spam empieza creyendo que el $20\%$ de los correos son spam (prior) y actualiza esa creencia según las palabras que aparecen. Es la base de muchos modelos de inteligencia artificial.

#### 💬 Conversación de estudio: «Datos y azar»

**Profesora Sandra:** Se lanzan dos dados. ¿Probabilidad de que sumen 7?

**Alumno Tomás:** Hay 6 combinaciones de 36: 1/6.

**Sandra:** ¿Y la media de 4, 6 y 8?

**Tomás:** 6. La varianza es ((−2)² + 0 + 2²)/3 = 8/3 y la desviación ≈ 1,63.

**Sandra:** ¿Y si te dicen que una prueba positiva…?

**Tomás:** Uso Bayes: no basta la sensibilidad; importa cuánta gente tiene la enfermedad.

### Resultados y fórmulas

- Posterior ∝ Verosimilitud × Prior


### Otro ejemplo

Un filtro de spam empieza creyendo que 20% de correos son spam y actualiza esa creencia según las palabras que aparecen.

### Problema de autoevaluación
En el enfoque bayesiano, la distribución a posteriori se obtiene combinando:
- A) Media y moda
- B) El prior y la verosimilitud
- C) Dos muestras
- D) La varianza y el rango

<details><summary>Ver respuesta</summary>

**B**. Posterior $\propto$ verosimilitud × prior.

</details>
