**Matemáticas · 7**

# 7.6 · Espacios vectoriales, independencia, base y rango

### Idea intuitiva
Vectores independientes apuntan a direcciones realmente distintas. Si uno es solo una versión estirada de otro, son dependientes y no aportan información nueva. Una base es el grupo mínimo de direcciones con el que llegas a cualquier lugar.

### Desarrollo
**Definiciones.** Vectores son **linealmente independientes** si ninguno es combinación lineal de los otros. Una **base** es un conjunto independiente que genera el espacio; su número de elementos es la **dimensión**. El **rango** de una matriz es el número de filas (o columnas) independientes: es el número de pivotes de su forma escalonada.

**Ejemplo resuelto.** $(1,0)$ y $(0,1)$ forman una base de $\mathbb R^2$. En cambio $(1,2)$ y $(2,4)$ son dependientes, porque $(2,4)=2(1,2)$; la matriz que los tiene como filas tiene rango $1$.

### Resultados y fórmulas

$$\displaystyle \text{Rango}(A) = \text{número de pivotes en la forma escalonada}$$


### Otro ejemplo

(1, 0) y (0, 1) son base de ℝ².

(1, 2) y (2, 4) son dependientes: (2, 4) = 2·(1, 2).

### Problema de autoevaluación
¿Son linealmente independientes (1, 3) y (2, 6)?
- A) Sí
- B) No
- C) Solo en $\mathbb{R} ^{3}$
- D) Depende del orden

<details><summary>Ver respuesta</summary>

**B**. (2, 6) $= 2 \cdot (1, 3)$.

</details>
