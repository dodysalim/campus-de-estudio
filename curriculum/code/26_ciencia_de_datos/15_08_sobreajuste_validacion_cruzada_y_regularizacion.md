**Ciencia de Datos · 15**

# 15.8 · Sobreajuste, validación cruzada y regularización

### Explicado fácil
Sobreajuste es memorizar en vez de entender, como el estudiante que se aprende las respuestas del cuaderno y falla con preguntas nuevas. Subajuste es no estudiar lo suficiente. La validación cruzada toma varios exámenes de práctica distintos para medir mejor.

### Explicación completa
Subajuste: el modelo es demasiado simple (falla en train y test). Sobreajuste: memoriza el train y falla en datos nuevos. Validación cruzada k-fold: divide en k partes y evalúa k veces para una estimación robusta. Regularización (L1 Lasso, L2 Ridge) penaliza modelos complejos. Ajuste de hiperparámetros: GridSearch o RandomSearch.

### Fórmulas y reglas

$$\displaystyle \text{Ridge:}\ \text{minimizar Error } + \lambda \sum \beta ^{2}$$

$$\displaystyle \text{Lasso:}\ \text{Error } + \lambda \sum |\beta |$$


### Ejemplo

```
Train 99% y test 70%: sobreajuste. Solución: más datos, regularizar, modelo más simple.
```

### Pregunta de práctica
Un modelo con 98% en entrenamiento y 65% en prueba probablemente sufre:
- A) Subajuste
- B) Sobreajuste
- C) Fuga de datos negativa
- D) Nada

<details><summary>Ver respuesta</summary>

**B**. Gran diferencia train/test = sobreajuste.

</details>
