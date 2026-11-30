**Matemáticas · 7**

# 7.8 · Álgebra lineal en datos y machine learning

### Idea intuitiva
Una tabla de datos (clientes × variables) es una matriz. Las fotos son matrices de píxeles. Las redes neuronales multiplican matrices millones de veces. Por eso el álgebra lineal es el idioma de la inteligencia artificial.

### Desarrollo
**Idea.** Un conjunto de datos es una matriz $X$: filas $=$ observaciones, columnas $=$ variables. La **regresión lineal** busca $\beta$ que minimiza $\|y-X\beta\|^2$, y cumple las **ecuaciones normales**

$$X^\top X\,\beta=X^\top y\ \Rightarrow\ \beta=(X^\top X)^{-1}X^\top y .$$

Las redes neuronales son productos de matrices con funciones no lineales; los *embeddings* representan palabras como vectores, y su parecido se mide con la **similitud coseno** $\dfrac{\mathbf u\cdot\mathbf v}{|\mathbf u||\mathbf v|}$.

**Ejemplo.** Una imagen de $28\times28$ píxeles es un vector de $784$ números.

#### 💬 Conversación de estudio: «Matrices que transforman»

**Tutor Hugo:** Multiplica A = [[1, 2], [3, 4]] por el vector (1, 1).

**Alumna Mariana:** Fila por columna: (1+2, 3+4) = (3, 7).

**Hugo:** ¿Cuál es el determinante de A?

**Mariana:** 1·4 − 2·3 = −2. Como es distinto de cero, A es invertible.

**Hugo:** ¿Y qué son los valores propios?

**Mariana:** Los λ tales que A v = λ v para un vector v no nulo: direcciones que la matriz solo estira. Se usan en PCA y en machine learning.

### Resultados y fórmulas

$$\displaystyle \beta = \left(X^{\top }X\right)^{-1}X^{\top }y$$

$$\displaystyle \text{Similitud coseno } = u \cdot \frac{v}{|u||v|}$$


### Otro ejemplo

Una imagen de 28×28 píxeles es un vector de 784 números.

### Problema de autoevaluación
En una tabla de datos con 1000 clientes y 12 variables, la matriz X tiene tamaño:
- A) $12 \times 1000$
- B) $1000 \times 12$
- C) $1000 \times 1000$
- D) $12 \times 12$

<details><summary>Ver respuesta</summary>

**B**. Filas = observaciones (1000), columnas = variables (12).

</details>
