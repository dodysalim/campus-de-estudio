**Matemáticas · 3**

# 3.3 · Funciones definidas a trozos

### Idea intuitiva
Son funciones con reglas distintas según el tramo, como las tarifas del taxi: un precio fijo los primeros kilómetros y otro precio por cada kilómetro extra. Para calcular, primero ves en qué tramo estás.

### Desarrollo
**Definición.** Una función **a trozos** usa fórmulas distintas en distintos intervalos:

$$f(x)=\begin{cases}f_1(x),&x<a\\f_2(x),&x\ge a\end{cases}$$

Para evaluar, primero se identifica el intervalo al que pertenece $x$.

**Ejemplo resuelto (tarifa de taxi).** $T(d)=\begin{cases}1{,}50,&d\le1\\1{,}50+0{,}40(d-1),&d>1\end{cases}$. Para $d=6$: $1{,}50+0{,}40\cdot5=\$3{,}50$.

**Observación.** Es **continua** en $x=a$ si ambas fórmulas dan el mismo valor allí.

### Resultados y fórmulas

- f(x) = { f₁(x) si x < a; f₂(x) si x ≥ a }


### Otro ejemplo

Tarifa de taxi: \$1,50 si d ≤ 1 km;

\$1,50 + 0,40(d − 1) si d > 1.

Para 6 km: 1,50 + 2,00 = \$3,50.

### Problema de autoevaluación
Si f(x) = x² para $x < 0$ y $f(x) = 2x + 1$ para $x \ge 0$, ¿cuánto vale $f(- 3) + f(2)$?
- A) 14
- B) 4
- C) 10
- D) −4

<details><summary>Ver respuesta</summary>

**A**. $f(- 3) = 9$ y $f(2) = 5$; total 14.

</details>
