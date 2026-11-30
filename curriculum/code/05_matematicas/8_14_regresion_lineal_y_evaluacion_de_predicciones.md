**Matemáticas · 8**

# 8.14 · Regresión lineal y evaluación de predicciones

### Idea intuitiva
La regresión traza la recta que mejor pasa entre los puntos para predecir. Si cada hora de estudio sube la nota en promedio 5 puntos, puedes estimar la nota de quien estudie 8 horas. $R^{2}$ dice qué tan bien predice la recta.

### Desarrollo
**Definición.** La **recta de regresión** $\hat y=a+bx$ minimiza la suma de los errores al cuadrado (mínimos cuadrados):

$$b=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2},\qquad a=\bar y-b\bar x,\qquad R^2=r^2,\qquad \mathrm{MSE}=\frac{\sum(y_i-\hat y_i)^2}{n}.$$

$R^2$ es la fracción de la variación explicada por el modelo.

**Ejemplo resuelto.** Con $\hat y=20+5x$ (nota según horas de estudio), para $8$ horas se predice $20+40=60$ puntos.

### Resultados y fórmulas

$$\displaystyle b = \frac{\sum (x_{i} - \bar{x})(y_{i} - ȳ)}{\sum \left(x_{i} - \bar{x}\right)^{2}}$$

$$\displaystyle a = ȳ - b \cdot \bar{x}$$

$$\displaystyle R^{2} = r^{2}$$

$$\displaystyle \mathrm{MSE} = \frac{\sum \left(y_{i} - ŷ_{i}\right)^{2}}{n}$$


### Otro ejemplo

Si ŷ = 20 + 5x (nota según horas), con 8 horas se predice 20 + 40 = 60 puntos.

### Problema de autoevaluación
Si r = 0,9, ¿qué porcentaje de la variación de y explica el modelo?
- A) 90%
- B) 81%
- C) 9%
- D) 0,9%

<details><summary>Ver respuesta</summary>

**B**. R² = 0,9² = 0,81.

</details>
