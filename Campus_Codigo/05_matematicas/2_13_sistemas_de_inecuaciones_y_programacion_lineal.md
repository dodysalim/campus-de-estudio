**Matemáticas · 2**

# 2.13 · Sistemas de inecuaciones y programación lineal

### Idea intuitiva
Las restricciones (presupuesto, tiempo, material) dibujan una zona en el plano donde las soluciones están permitidas. La mejor solución, la de mayor ganancia o menor costo, siempre está en una esquina de esa zona. Solo hay que probar las esquinas.

### Desarrollo
**Definición.** Un sistema de inecuaciones determina una **región factible** en el plano. En **programación lineal** se optimiza una función objetivo $z=ax+by$ sobre esa región.

**Teorema.** Si la región factible es acotada, el máximo y el mínimo de $z$ se alcanzan en **vértices**.

**Ejemplo resuelto.** Maximizar $z=3x+2y$ con $x+y\le4,\ x\le3,\ x,y\ge0$. Vértices: $(0,0)\to0$; $(3,0)\to9$; $(3,1)\to11$; $(0,4)\to8$. El máximo es $z=11$ en $(3,1)$.

### Resultados y fórmulas

- Evalúa z en cada vértice de la región factible


### Otro ejemplo

Maximizar z = 3x + 2y con x + y ≤ 4, x ≤ 3, x, y $\ge 0$.

Vértices: (0,0)→0;

$$\displaystyle (3{,}0) \to 9$$

$$\displaystyle (3{,}1) \to 11$$

$$\displaystyle (0{,}4) \to 8$$

Máximo z = 11 en (3, 1).

### Problema de autoevaluación
En un problema de programación lineal, ¿dónde se encuentra la solución óptima?
- A) En el centro de la región
- B) En un vértice de la región factible
- C) Fuera de la región
- D) En el origen siempre

<details><summary>Ver respuesta</summary>

**B**. Teorema fundamental de la programación lineal.

</details>
