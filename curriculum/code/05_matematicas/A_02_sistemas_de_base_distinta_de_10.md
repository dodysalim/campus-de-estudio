**Matemáticas · A**

# A.2 · Sistemas de base distinta de 10

### Idea intuitiva
Ahora imagina que las cajas solo admiten 2 manzanas. Así cuentan las computadoras: con cajas de 2 (sistema binario). 5 manzanas $= 1$ caja de cuatro + 0 de dos + 1 suelta $= 101_{2}$. Cambiar de base es solo cambiar el tamaño de las cajas.

### Desarrollo
**Definición.** Un número natural $N$ se escribe en **base** $b\ge 2$ como una suma de potencias de $b$ con coeficientes (cifras) entre $0$ y $b-1$:

$$N=\sum_{k=0}^{n} a_k\, b^{k},\qquad 0\le a_k\le b-1 .$$

**Desarrollo.** *De base $b$ a base 10*: se aplica la fórmula anterior (valor posicional). *De base 10 a base $b$*: se divide $N$ repetidamente entre $b$ y se leen los **restos de abajo hacia arriba**. Esto funciona porque cada división separa la cifra menos significativa: $N=b\cdot q_1+a_0$, luego $q_1=b\cdot q_2+a_1$, etc.

**Ejemplo resuelto.** Pasar $45$ a base 2:

| División | Cociente | Resto |
|---|---|---|
| $45\div 2$ | $22$ | $1$ |
| $22\div 2$ | $11$ | $0$ |
| $11\div 2$ | $5$ | $1$ |
| $5\div 2$ | $2$ | $1$ |
| $2\div 2$ | $1$ | $0$ |
| $1\div 2$ | $0$ | $1$ |

Leyendo los restos hacia arriba: $45=101101_{(2)}$. Comprobación: $2^5+2^3+2^2+2^0=32+8+4+1=45$ ✓.

**Atajo útil.** La base 16 (hexadecimal) agrupa cuatro bits: $1111_{(2)}=F_{(16)}$. Por eso los colores web como `#FF8800` son tres bytes en base 16.

**Error frecuente.** Leer los restos en el orden en que salen (de arriba hacia abajo) en vez de invertirlos.

### Resultados y fórmulas

$$\displaystyle \left(d_{n}...d_{1}d_{0}\right)_{b} = d_{n} \cdot b^{n} + ... + d_{1} \cdot b + d_{0}$$


### Otro ejemplo

$$\displaystyle 101101_{2} = 32 + 8 + 4 + 1 = 45$$

Para 45 a base 2: 45÷2 = 22 r1, 22÷2 = 11 r0, 11÷2 = 5 r1, 5÷2 = 2 r1, 2÷2 = 1 r0, 1 → 101101₂.

### Ejercicios propuestos
1. Convierte 25 a binario.
2. Convierte $212_{3}$ a base 10.
3. Convierte 100 a base 5.

<details><summary>Ver respuestas</summary>

1. $11001_{2}$
2. $2 \cdot 9 + 1 \cdot 3 + 2 = 23$
3. $400_{5}$

</details>

### Problema de autoevaluación
¿Cuánto vale $1101_{2}$ en base 10?
- A) 11
- B) 13
- C) 15
- D) 1101

<details><summary>Ver respuesta</summary>

**B**. $8 + 4 + 0 + 1 = 13$.

</details>
