**Matemáticas · A**

# A.8 · Divisibilidad y criterios

### Idea intuitiva
Divisible significa que se reparte sin que sobre nada. Los criterios son atajos para saberlo sin dividir: un número es divisible entre 2 si es par; entre 5 si termina en 0 o 5; entre 3 si al sumar sus cifras sale un múltiplo de 3 (123 → 1 + 2 + 3 = 6 ✓).

### Desarrollo
**Definición.** $a$ es **divisible** entre $b\neq0$ si existe un entero $k$ con $a=b\cdot k$. Los *criterios de divisibilidad* permiten decidirlo sin dividir.

| Entre | Criterio |
|---|---|
| $2$ | termina en cifra par |
| $3$ | la suma de cifras es múltiplo de $3$ |
| $4$ | las dos últimas cifras forman un múltiplo de $4$ |
| $5$ | termina en $0$ ó $5$ |
| $9$ | la suma de cifras es múltiplo de $9$ |
| $11$ | (suma de cifras en posición impar) $-$ (suma en posición par) es múltiplo de $11$ |

**Por qué funciona el criterio del $3$ y del $9$.** Como $10\equiv 1\pmod 9$, resulta $10^k\equiv1$ y por tanto $N\equiv$ (suma de sus cifras) $\pmod 9$. Lo mismo vale para $3$.

**Ejemplo resuelto.** $N=7128$: suma de cifras $7+1+2+8=18$, múltiplo de $3$ y de $9$; las dos últimas cifras $28=4\cdot7$, luego divisible entre $4$; para $11$: $(8+1)-(2+7)=0$ ✓, divisible entre $11$.


### Otro ejemplo

7 128: suma de cifras 18 → divisible entre 3 y 9;

termina en 28 → entre 4.

Para 11: (8 + 1) − (2 + 7) = 0 → también entre 11.

### Ejercicios propuestos
1. ¿Es 5 346 divisible entre 6?
2. ¿Qué cifra va en 37_ para que sea divisible entre 3 y 5?
3. ¿Es 9 284 divisible entre 11?

<details><summary>Ver respuestas</summary>

1. Sí: es par y 5+3+4+6 $= 18$
2. 5, porque 375 termina en 5 y 3+7+5 = 15 (370 no sirve: 3+7+0 $= 10$)
3. Sí: (4 + 2) − (8 + 9) = −11

</details>

### Problema de autoevaluación
¿Cuál de estos números es divisible entre 9?
- A) 4 512
- B) 7 335
- C) 8 109
- D) 2 071

<details><summary>Ver respuesta</summary>

**C**. $8 + 1 + 0 + 9 = 18$, múltiplo de 9.

</details>
