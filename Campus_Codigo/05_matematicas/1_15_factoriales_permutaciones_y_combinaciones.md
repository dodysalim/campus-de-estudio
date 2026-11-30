**Matemáticas · 1**

# 1.15 · Factoriales, permutaciones y combinaciones

### Idea intuitiva
El factorial 4! $= 4 \cdot 3 \cdot 2 \cdot 1$ cuenta de cuántas formas ordenas 4 frutas en una fila. Permutación: importa el orden (presidente y secretario no es lo mismo que secretario y presidente). Combinación: no importa (elegir 2 frutas para una ensalada).

### Desarrollo
**Definiciones.** $n!=n(n-1)\cdots2\cdot1$, con $0!=1$.

$$P(n,r)=\frac{n!}{(n-r)!}\ \ (\text{importa el orden}),\qquad C(n,r)=\binom nr=\frac{n!}{r!\,(n-r)!}\ \ (\text{no importa}).$$

**Principio multiplicativo.** Si una tarea se hace de $m$ formas y otra, independiente, de $n$ formas, ambas se hacen de $m\cdot n$ formas.

**Ejemplo resuelto.** Elegir presidente y secretario entre $5$ personas: $P(5,2)=5\cdot4=20$. Elegir un comité de $2$: $C(5,2)=\frac{20}{2}=10$ (cada comité se contó $2!$ veces como ordenado).

### Resultados y fórmulas

- n!
$$\displaystyle P(n,r) = \frac{n!}{(n - r)!}$$
$$\displaystyle C(n,r) = \frac{n!}{r!(n - r)!}$$
$$\displaystyle 0! = 1$$


### Otro ejemplo

¿De cuántas formas elegir presidente y secretario entre 5? P(5,2) = 20.

¿Comités de 2? C(5,2) = 10.

### Problema de autoevaluación
¿Cuántos grupos de 3 personas se forman con 7 personas?
- A) 21
- B) 35
- C) 210
- D) 343

<details><summary>Ver respuesta</summary>

**B**. $C(7{,}3) = \frac{7!}{3! \cdot 4!} = 35$.

</details>
