**Matemáticas · B**

# B.32 · Progresiones y logaritmos

### Idea intuitiva
Una progresión es una fila de números con patrón: sumar siempre lo mismo (aritmética) o multiplicar siempre por lo mismo (geométrica), como ahorrar \$5 más cada semana o duplicar lo ahorrado. El logaritmo responde «¿cuántas veces multipliqué?»: log₂ 8 = 3 porque 2 · 2 · 2 = 8.

### Desarrollo
**Progresiones.** Aritmética (diferencia $d$): $a_n=a_1+(n-1)d$ y $S_n=\dfrac{n(a_1+a_n)}2$. Geométrica (razón $r$): $a_n=a_1r^{\,n-1}$ y $S_n=a_1\dfrac{r^n-1}{r-1}$ ($r\ne1$).

**Logaritmo.** $\log_bN=x\iff b^x=N$ (con $b>0,\ b\ne1,\ N>0$). Propiedades:

$$\log(ab)=\log a+\log b,\qquad \log\frac ab=\log a-\log b,\qquad \log a^n=n\log a .$$

**Ejemplo resuelto.** Interpolar $3$ medios aritméticos entre $2$ y $14$: $d=\frac{14-2}{4}=3$, y la sucesión es $2,5,8,11,14$. Resolver $3^x=20$: $x=\frac{\log20}{\log3}\approx2{,}73$.

#### 💬 Conversación de estudio: «Ecuaciones y problemas de álgebra»

**Profesora Ana:** Si x² − 5x + 6 = 0, ¿cuáles son las raíces?

**Alumno Pedro:** Factorizo: (x − 2)(x − 3) = 0; x = 2 o x = 3.

**Ana:** ¿Y con la fórmula general?

**Pedro:** x = [5 ± √(25 − 24)]/2 = (5 ± 1)/2, o sea 3 y 2. El discriminante b² − 4ac = 1 positivo indica dos raíces reales distintas.

**Ana:** ¿Y un sistema como x + y = 10, x − y = 2?

**Pedro:** Sumo: 2x = 12, x = 6 y y = 4.

### Resultados y fórmulas

$$\displaystyle S_{n} (\text{arit}.) = \frac{n(a_{1} + a_{n})}{2}$$

$$\displaystyle S_{n} (\text{geom}.) = \frac{a_{1}(r^{n} - 1)}{r - 1}$$

$$\displaystyle \log\left(ab\right) = \log a + \log b$$

$$\displaystyle \log a^{n} = n \log a$$


### Otro ejemplo

Interpolar 3 medios aritméticos entre 2 y 14: d = (14 − 2)/4 = 3 → 2, 5, 8, 11, 14.

$$\displaystyle 3^{x} = 20 \Rightarrow x = \frac{\log 20}{\log 3} \approx 2{,}73$$

### Ejercicios propuestos
1. Interpola 2 medios geométricos entre 3 y 81.
2. Calcula $\log _{2}64$.
3. Resuelve 2ˣ $= 32$.

<details><summary>Ver respuestas</summary>

1. 9 y 27
2. 6
3. $x = 5$

</details>

### Problema de autoevaluación
Si log 2 ≈ 0,301, ¿cuánto vale log 8?
- A) 0,903
- B) 2,408
- C) 0,602
- D) 0,0903

<details><summary>Ver respuesta</summary>

**A**. log 8 = log 2³ = 3·0,301 = 0,903.

</details>
