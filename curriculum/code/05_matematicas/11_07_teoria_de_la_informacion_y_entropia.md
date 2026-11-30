**Matemáticas · 11**

# 11.7 · Teoría de la información y entropía

### Idea intuitiva
La entropía mide la sorpresa o incertidumbre. Lanzar una moneda justa tiene más sorpresa que una moneda con dos caras iguales (siempre sabes el resultado). Se mide en bits: preguntas de sí o no necesarias para adivinar.

### Desarrollo
**Definición.** La **entropía** mide la incertidumbre de una variable en bits:

$$H(X)=-\sum_ip_i\log_2p_i .$$

Una moneda justa tiene $1$ bit; una moneda que siempre sale cara, $0$. Se usa en compresión de datos y en árboles de decisión (ganancia de información).

**Ejemplo resuelto.** Dado justo: $H=-6\cdot\frac16\log_2\frac16=\log_26\approx2{,}58$ bits.

### Resultados y fórmulas

$$\displaystyle H(X) = - \sum p_{i} \cdot \log _{2}p_{i}$$


### Otro ejemplo

Dado justo: H = log₂ 6 ≈ 2,58 bits.

### Problema de autoevaluación
¿Cuál es la entropía de una moneda justa?
- A) 0 bits
- B) 0,5 bits
- C) 1 bit
- D) 2 bits

<details><summary>Ver respuesta</summary>

**C**. $- 2 \cdot (0{,}5 \cdot \log _{2}0{,}5) = 1$.

</details>
