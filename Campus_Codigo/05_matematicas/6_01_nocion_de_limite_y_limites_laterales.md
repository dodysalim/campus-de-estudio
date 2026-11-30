**Matemáticas · 6**

# 6.1 · Noción de límite y límites laterales

### Idea intuitiva
Un límite pregunta: ¿a qué valor se acerca la función cuando x se acerca a un número? Como acercarse a una puerta paso a paso sin llegar a tocarla: igual sabes dónde está. Si al acercarte por la izquierda y por la derecha llegas a lugares distintos, el límite no existe.

### Desarrollo
**Definición (intuitiva).** $\displaystyle\lim_{x\to a}f(x)=L$ significa que $f(x)$ se acerca tanto como se quiera a $L$ cuando $x$ se acerca a $a$ (sin importar el valor en $x=a$). **Teorema:** el límite existe si y solo si los límites laterales coinciden:

$$\lim_{x\to a}f(x)=L\iff\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=L .$$

**Ejemplo resuelto.** $\displaystyle\lim_{x\to2}(3x+1)=7$. Si $f(x)=1$ para $x<0$ y $f(x)=2$ para $x\ge0$, los laterales en $0$ son $1$ y $2$: el límite **no existe**.

### Resultados y fórmulas

$$\displaystyle \lim f(x) \text{existe } \Leftrightarrow \lim\left(x \to a^{-}\right) f(x) = \lim\left(x \to a^{+}\right) f(x)$$


### Otro ejemplo

$$\displaystyle \lim\left(x \to 2\right) (3x + 1) = 7$$

Si f(x) = 1 para $x < 0$ y 2 para $x \ge 0$, el límite en 0 no existe.

### Problema de autoevaluación
¿Cuánto vale lim(x→3) (x² − 1)?
- A) 8
- B) 9
- C) 6
- D) No existe

<details><summary>Ver respuesta</summary>

**A**. Sustitución directa: $9 - 1 = 8$.

</details>
