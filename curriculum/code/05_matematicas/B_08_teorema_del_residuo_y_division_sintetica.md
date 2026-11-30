**Matemáticas · B**

# B.8 · Teorema del residuo y división sintética

### Idea intuitiva
Para saber cuánto sobra al dividir un polinomio entre (x $- 2$), no hace falta dividir: reemplaza x por 2 y lo que salga es el residuo. Si sale 0, la división es exacta: como comprobar si 12 manzanas se reparten exactas entre 3 personas.

### Desarrollo
**Teorema del residuo.** El residuo de dividir $P(x)$ entre $(x-a)$ es $P(a)$.

**Teorema del factor.** $(x-a)$ es factor de $P(x)\iff P(a)=0$.

**Demostración.** Por el algoritmo de la división, $P(x)=(x-a)q(x)+r$ con $r$ constante. Al evaluar en $x=a$ resulta $P(a)=r$.

**División sintética (Ruffini).** Se usa solo con los coeficientes y la raíz $a$: se baja el primer coeficiente y cada coeficiente siguiente se suma con el producto de $a$ por el anterior.

**Ejemplo resuelto.** $P(x)=x^3-4x^2+x+6$ entre $(x-2)$: $P(2)=8-16+2+6=0$, luego $(x-2)$ es factor. Por Ruffini con $a=2$ y coeficientes $1,-4,1,6$: $1;\ -2;\ -3;\ 0$, el cociente es $x^2-2x-3=(x-3)(x+1)$.

### Resultados y fórmulas

$$\displaystyle R = P(a)$$
- Para (x + a), evaluar P(−a)


### Otro ejemplo

P(x) = x³ − 4x² + x + 6 entre (x − 2): P(2) = 8 − 16 + 2 + 6 = 0 → (x − 2) es factor.

### Ejercicios propuestos
1. Residuo de $(2x^{3} + x - 5) \div (x - 2)$.
2. ¿Es (x $+ 1$) factor de x³ + 1?
3. Divide por Ruffini $(x^{3} - 6x^{2} + 11x - 6) \div (x - 1)$.

<details><summary>Ver respuestas</summary>

1. 13
2. Sí, $P(- 1) = 0$
3. $x^{2} - 5x + 6$

</details>

### Problema de autoevaluación
¿Cuál es el residuo de (x⁴ − 3x² + 2) ÷ (x − 1)?
- A) 0
- B) 1
- C) 2
- D) −1

<details><summary>Ver respuesta</summary>

**A**. $P(1) = 1 - 3 + 2 = 0$.

</details>
