**Ciencia de Datos · 15**

# 15.4 · Árboles de decisión, Random Forest y Boosting

### Explicado fácil
Un árbol de decisión es el juego de las 20 preguntas: ¿es rojo?, ¿es redondo?… hasta adivinar. Random Forest pregunta a cientos de árboles y vota, como pedir la opinión de muchas personas. Boosting entrena árboles en fila, cada uno corrigiendo los errores del anterior.

### Explicación completa
Un árbol hace preguntas sucesivas (¿ingreso > 1000?) hasta llegar a una predicción; es fácil de interpretar pero se sobreajusta. Random Forest promedia muchos árboles entrenados con muestras distintas (bagging). Gradient Boosting (XGBoost, LightGBM) entrena árboles en secuencia, cada uno corrigiendo los errores del anterior; suele ganar en datos tabulares.

### Fórmulas y reglas

$$\displaystyle \text{Gini } = 1 - \sum p_{i}^{2}$$

$$\displaystyle \text{Ganancia de información } = H(\text{padre}) - \sum (\frac{n_{i}}{n}) \cdot H(\text{hijo}_{i})$$


### Ejemplo

```
Árbol para préstamo: ¿ingresos > $1000? → ¿deudas < 30%? → aprobar.
```

### Pregunta de práctica
La técnica que combina muchos árboles entrenados en secuencia corrigiendo errores es:
- A) Random Forest
- B) Gradient Boosting
- C) KNN
- D) PCA

<details><summary>Ver respuesta</summary>

**B**. Boosting entrena secuencialmente.

</details>
