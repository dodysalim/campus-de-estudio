**Matemáticas · 6**

# 6.13 · Cálculo multivariable

### Idea intuitiva
Cuando una función depende de varias cosas (el precio de una pizza depende del tamaño y de los ingredientes), la derivada parcial mide cómo cambia si mueves solo una de ellas. El gradiente es la flecha que apunta hacia donde la función sube más rápido.

### Desarrollo
**Definiciones.** Para $f(x,y)$, la **derivada parcial** $\frac{\partial f}{\partial x}$ deriva respecto a $x$ dejando $y$ constante. El **gradiente** $\nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y}\right)$ apunta en la dirección de máximo crecimiento (base del *descenso de gradiente* en aprendizaje automático). Con restricción $g=0$, los óptimos cumplen $\nabla f=\lambda\nabla g$ (multiplicadores de Lagrange). Las integrales dobles calculan volúmenes.

**Ejemplo resuelto.** $f(x,y)=x^2y+3y$: $\ \frac{\partial f}{\partial x}=2xy$ y $\ \frac{\partial f}{\partial y}=x^2+3$.

#### 💬 Conversación de estudio: «Cambio y acumulación»

**Profesor Rodrigo:** ¿Cuál es la derivada de x²?

**Estudiante Paula:** 2x. Representa la pendiente de la recta tangente en cada punto.

**Rodrigo:** ¿Cómo hallas el mínimo de f(x) = x² − 4x + 3?

**Paula:** Derivo: 2x − 4 = 0, x = 2. La segunda derivada es positiva, así que es un mínimo, y vale f(2) = −1.

**Rodrigo:** ¿Y la integral de 2x?

**Paula:** x² + C. Y la integral definida de 0 a 3 de 2x es 9: el área bajo la recta.

### Resultados y fórmulas

$$\displaystyle \nabla f = (\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y})$$

$$\displaystyle \text{Lagrange:}\ \nabla f = \lambda \nabla g$$


### Otro ejemplo

$$\displaystyle f(x, y) = x^{2}y + 3y: \frac{\partial f}{\partial x} = 2xy$$

$$\displaystyle \frac{\partial f}{\partial y} = x^{2} + 3$$

### Problema de autoevaluación
Si f(x, y) = 3x² + 2xy, ¿cuánto vale $\frac{\partial f}{\partial x}$?
- A) $6x + 2y$
- B) 6x
- C) 2x
- D) $6x + 2$

<details><summary>Ver respuesta</summary>

**A**. Derivando respecto a x con y constante: $6x + 2y$.

</details>
