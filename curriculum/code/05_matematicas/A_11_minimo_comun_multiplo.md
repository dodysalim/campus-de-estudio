**Matemáticas · A**

# A.11 · Mínimo común múltiplo

### Idea intuitiva
Un bus pasa cada 4 minutos y otro cada 6. Si salen juntos, ¿cuándo coinciden otra vez? A los 12 minutos: el primer número que está en las dos «tablas» (4, 8, 12… y 6, 12…). Eso es el MCM.

### Desarrollo
**Definición.** El **mínimo común múltiplo** $\operatorname{MCM}(a,b)$ es el menor entero positivo que es múltiplo de ambos.

**Método.** Con la factorización, se toman **todos** los primos (comunes y no comunes) con el **mayor** exponente. Además, para dos números:

$$\operatorname{MCM}(a,b)\cdot\operatorname{MCD}(a,b)=a\cdot b .$$

**Ejemplo resuelto.** $\operatorname{MCM}(12,18,30)$:

$$12=2^2\cdot3,\quad 18=2\cdot3^2,\quad 30=2\cdot3\cdot5\ \Rightarrow\ 2^2\cdot3^2\cdot5=180 .$$

Comprobación con la fórmula para dos números: $\operatorname{MCM}(12,18)=\frac{12\cdot18}{\operatorname{MCD}(12,18)}=\frac{216}{6}=36$.

**Aplicación.** Tres luces parpadean cada $12$, $18$ y $30$ segundos. Volverán a coincidir cada $180$ segundos.

### Resultados y fórmulas

$$\displaystyle \mathrm{MCM} = \text{todos los factores con mayor exponente}$$

$$\displaystyle \mathrm{MCD}(a,b) \cdot \mathrm{MCM}(a,b) = a \cdot b$$


### Otro ejemplo

$$\displaystyle \mathrm{MCM}(12, 18, 30): 2^{2} \cdot 3, 2 \cdot 3^{2}, 2 \cdot 3 \cdot 5 \to 2^{2} \cdot 3^{2} \cdot 5 = 180$$

### Ejercicios propuestos
1. Calcula MCM(8, 12).
2. Calcula MCM(15, 20, 25).
3. Si MCD(a,b) $= 6$ y $a \cdot b = 432$, ¿cuánto vale MCM(a,b)?

<details><summary>Ver respuestas</summary>

1. 24
2. 300
3. 72

</details>

### Problema de autoevaluación
Tres alarmas suenan cada 4, 6 y 10 minutos. Si sonaron juntas a las 8:00, ¿cuándo vuelven a coincidir?
- A) 8:20
- B) 8:30
- C) 8:60
- D) 9:00

<details><summary>Ver respuesta</summary>

**D**. MCM(4, 6, 10) = 60 minutos → 9:00.

</details>
