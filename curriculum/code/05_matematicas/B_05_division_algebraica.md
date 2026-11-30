**Matemáticas · B**

# B.5 · División algebraica

### Idea intuitiva
Dividir polinomios es como repartir una canasta grande en grupos iguales. Preguntas: ¿cuántas veces cabe el divisor? Restas lo que ya repartiste y sigues con lo que sobra, igual que la división larga de la escuela.

### Desarrollo
**Teorema (algoritmo de la división).** Dados polinomios $D(x)$ y $d(x)\neq0$, existen únicos $q(x)$ (cociente) y $r(x)$ (residuo) tales que

$$D(x)=d(x)\,q(x)+r(x),\qquad \operatorname{gr}r<\operatorname{gr}d\ \text{ o } r=0 .$$

**Método (división larga).** Se ordenan ambos polinomios en potencias descendentes; se divide el primer término del dividendo entre el del divisor; se multiplica el resultado por el divisor y se resta; se repite con lo que queda.

**Ejemplo resuelto.** $(x^2+5x+6)\div(x+2)$:

1. $x^2\div x=x$; $x(x+2)=x^2+2x$; resta: $3x+6$.
2. $3x\div x=3$; $3(x+2)=3x+6$; resta: $0$.

Cociente $x+3$, residuo $0$. Comprobación: $(x+2)(x+3)=x^2+5x+6$ ✓.

### Resultados y fórmulas

$$\displaystyle a^{m} \div a^{n} = a^{m-n}$$

$$\displaystyle \text{Dividendo } = \text{divisor} \cdot \text{cociente } + \text{residuo}$$


### Otro ejemplo

$$\displaystyle (x^{2} + 5x + 6) \div (x + 2): x^{2} \div x = x$$

$$\displaystyle x(x + 2) = x^{2} + 2x$$

resta: 3x + 6;

$$\displaystyle 3x \div x = 3$$

$$\displaystyle 3(x + 2) = 3x + 6$$

residuo 0.

Cociente $x + 3$.

### Ejercicios propuestos
1. Divide $(6a^{3} - 9a^{2} + 3a) \div 3a$.
2. Divide $(x^{2} - x - 12) \div (x - 4)$.
3. Divide $(x^{3} - 8) \div (x - 2)$.

<details><summary>Ver respuestas</summary>

1. $2a^{2} - 3a + 1$
2. $x + 3$
3. $x^{2} + 2x + 4$

</details>

### Problema de autoevaluación
Divide $12x^{4}y^{3}$ entre $- 4x^{2}y$
- A) $- 3x^{2}y^{2}$
- B) $3x^{2}y^{2}$
- C) $- 3x^{6}y^{4}$
- D) $- 8x^{2}y^{2}$

<details><summary>Ver respuesta</summary>

**A**. 12/(−4) $= - 3; x^{4-2} = x^{2}; y^{3-1} = y^{2}$.

</details>
