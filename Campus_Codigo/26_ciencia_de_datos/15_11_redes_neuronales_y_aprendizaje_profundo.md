**Ciencia de Datos · 15**

# 15.11 · Redes neuronales y aprendizaje profundo

### Explicado fácil
Una red neuronal imita de forma muy simple al cerebro: muchas neuronas pequeñas que reciben números, los combinan y pasan el resultado a la siguiente capa. Al entrenar, ajusta millones de perillas (pesos) hasta que la salida sea correcta.

### Explicación completa
Una neurona calcula una suma ponderada más un sesgo y aplica una función de activación (ReLU, sigmoide). Las capas apiladas forman una red profunda. Se entrena con retropropagación (backpropagation) y descenso de gradiente minimizando una función de pérdida. Las CNN se usan en imágenes; los transformers, en texto.

### Fórmulas y reglas

$$\displaystyle \text{salida } = \text{activación}(\sum w_{i}x_{i} + b)$$

$$\displaystyle \text{ReLU}(z) = \max\left(0, z\right)$$


### Ejemplo

```
Una red para dígitos: 784 entradas (píxeles) → 128 neuronas ocultas → 10 salidas (0 a 9).
```

### Pregunta de práctica
El algoritmo que calcula cómo ajustar los pesos de una red neuronal propagando el error hacia atrás es:
- A) K-means
- B) Backpropagation
- C) PCA
- D) SQL

<details><summary>Ver respuesta</summary>

**B**. Retropropagación.

</details>
