**Ciencia de Datos · 15**

# 15.3 · Regresión lineal y logística

### Explicado fácil
La regresión lineal traza una recta para predecir números, como el precio de una casa según su tamaño. La logística predice probabilidades entre 0 y 1 para responder sí o no, como si un correo es spam.

### Explicación completa
Regresión lineal: predice un número (precio, ventas) con una combinación lineal de variables. Regresión logística: predice una probabilidad entre 0 y 1 para clasificar (¿comprará? sí/no) usando la función sigmoide.

### Fórmulas y reglas

$$\displaystyle \text{Lineal:}\ ŷ = \beta _{0} + \beta _{1}x_{1} + ... + \beta _{n}x_{n}$$

$$\displaystyle \text{Sigmoide:}\ \sigma (z) = \frac{1}{1 + e^{- z}}$$


### Ejemplo

```
Si σ(z) = 0,83 para un cliente, el modelo estima 83% de probabilidad de compra; con umbral 0,5 lo clasifica como «sí».
```

### Pregunta de práctica
¿Qué modelo usarías para predecir si un correo es spam o no?
- A) Regresión lineal
- B) Regresión logística
- C) K-means
- D) PCA

<details><summary>Ver respuesta</summary>

**B**. Es clasificación binaria.

</details>
