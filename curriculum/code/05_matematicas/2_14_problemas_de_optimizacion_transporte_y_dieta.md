**Matemáticas · 2**

# 2.14 · Problemas de optimización: transporte y dieta

### Idea intuitiva
Problema de la dieta: quieres comer suficiente proteína gastando lo menos posible. Problema del transporte: llevar productos de varias bodegas a varias tiendas con el menor costo. Los dos se resuelven con programación lineal.

### Desarrollo
**Modelos.** *Dieta:* minimizar el costo cumpliendo mínimos de nutrientes. *Transporte:* minimizar el costo de llevar productos de orígenes a destinos respetando oferta y demanda. En ambos: variables $\ge0$, restricciones lineales y función objetivo lineal.

**Ejemplo resuelto (dieta).** Alimento A: $\$2$ y $3$ g de proteína; B: $\$3$ y $5$ g. Se necesitan $\ge15$ g: minimizar $2x+3y$ con $3x+5y\ge15$. Vértices: $(5,0)\to10$ y $(0,3)\to9$. Lo más barato son $3$ unidades de B ($\$9$).

#### 💬 Conversación de estudio: «Despejar la incógnita»

**Tutora Andrea:** Un taxi cobra 1,50 USD de arranque más 0,40 por kilómetro. Pagué 7,50. ¿Cuántos kilómetros?

**Alumno Fabián:** 1,5 + 0,4x = 7,5 → 0,4x = 6 → x = 15 km.

**Andrea:** Ahora x² − 4x − 5 > 0.

**Fabián:** Factorizo: (x − 5)(x + 1) > 0; es positivo cuando x < −1 o x > 5.

### Resultados y fórmulas

$$\displaystyle \text{Variables } \ge 0$$
- restricciones de recursos
- función objetivo lineal


### Otro ejemplo

Dieta: alimento A (\$2, 3 g de proteína) y B (\$3, 5 g).

Necesito ≥ 15 g: min 2x + 3y con 3x + 5y ≥ 15.

Vértices (5,0)→10, (0,3)→9.

Lo más barato: 3 unidades de B.

### Problema de autoevaluación
Una fábrica gana \$40 por mesa y \$30 por silla. Si z representa la ganancia, la función objetivo es:
- A) $z = 30x + 40y$
- B) $z = 40x + 30y$
- C) z = 70(x + y)
- D) $z = 40x - 30y$

<details><summary>Ver respuesta</summary>

**B**. Con x = mesas e y = sillas: $z = 40x + 30y$.

</details>
