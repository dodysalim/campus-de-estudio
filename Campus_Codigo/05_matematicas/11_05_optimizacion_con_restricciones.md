**Matemáticas · 11**

# 11.5 · Optimización con restricciones

### Idea intuitiva
Optimizar es encontrar lo mejor posible con lo que tienes, como armar la mejor dieta con un presupuesto. El descenso de gradiente baja una montaña con niebla dando pasos siempre hacia donde el suelo baja más: así aprenden las inteligencias artificiales.

### Desarrollo
**Idea.** Encontrar el mejor valor de una función sujeto a condiciones. Con restricciones de igualdad se usan **multiplicadores de Lagrange**; hay también programación lineal y convexa. El **descenso de gradiente** minimiza paso a paso:

$$\theta\leftarrow\theta-\alpha\,\nabla f(\theta),\qquad \alpha=\text{tasa de aprendizaje}.$$

**Ejemplo resuelto.** Minimizar $f(x)=x^2$ con $\alpha=0{,}1$ desde $x=5$: $f'(x)=2x$, así $x\leftarrow5-0{,}1\cdot10=4$, luego $3{,}2$, $2{,}56,\ldots\to0$. Así se entrenan los modelos de IA.

### Resultados y fórmulas

$$\displaystyle \text{Descenso de gradiente:}\ \theta \leftarrow \theta - \alpha \cdot \nabla f(\theta), \alpha = \text{tasa de aprendizaje}$$


### Otro ejemplo

Minimizar $f(x) = x^{2}$ con α = 0,1 desde $x = 5$: x ← 5 − 0,1·10 = 4;

luego 3,2;

2,56...

tiende a 0.

### Problema de autoevaluación
En el descenso de gradiente, si la tasa de aprendizaje es demasiado grande:
- A) Converge más lento
- B) Puede no converger y oscilar
- C) Siempre llega al mínimo exacto
- D) No cambia nada

<details><summary>Ver respuesta</summary>

**B**. Los pasos saltan por encima del mínimo.

</details>
