**Matemáticas · A**

# A.1 · Número, cantidad y sistemas de numeración

### Idea intuitiva
Imagina que cuentas manzanas y las metes en cajas de 10. Cada caja llena es una «decena»; 10 cajas forman un «saco» (centena). En 347 hay 3 sacos, 4 cajas y 7 manzanas sueltas. Por eso la misma cifra vale distinto según el lugar que ocupa: el 3 de 347 vale 300, no 3.

### Desarrollo
**Definición.** Un *sistema de numeración* es un conjunto de símbolos y reglas para representar cantidades. El sistema **decimal** (base 10) es *posicional*: el valor de cada cifra depende del lugar que ocupa, y cada lugar vale diez veces el de su derecha.

$$\overline{a_n a_{n-1}\dots a_1 a_0}_{(10)} = a_n\cdot 10^{n} + a_{n-1}\cdot 10^{n-1}+\dots+a_1\cdot 10 + a_0 \qquad (0\le a_i\le 9)$$

**Desarrollo.** El sistema romano, en cambio, es *aditivo-sustractivo*: los símbolos $I=1,\ V=5,\ X=10,\ L=50,\ C=100,\ D=500,\ M=1000$ se suman, salvo cuando un símbolo menor precede a uno mayor, en cuyo caso se resta ($IV=4$, $IX=9$, $XC=90$, $CM=900$). No tiene cero ni posición, por eso es incómodo para calcular.

**Ejemplo resuelto.** Convertir $MCMXCIV$.

1. Se separa en grupos: $M\,|\,CM\,|\,XC\,|\,IV$.
2. Se evalúa cada grupo: $M=1000$; $CM=1000-100=900$; $XC=100-10=90$; $IV=5-1=4$.
3. Se suma: $1000+900+90+4=1994$.

**Error frecuente.** Repetir un símbolo más de tres veces seguidas ($IIII$ en lugar de $IV$) o restar símbolos no permitidos ($VX$ no existe).

**Para pensar.** ¿Por qué la invención del cero hizo posible el cálculo escrito? Porque permite distinguir $105$ de $15$: sin símbolo para «ningún grupo de diez», la notación posicional es ambigua.

### Resultados y fórmulas

$$\displaystyle \text{Valor posicional:}\ 4\,725 = 4 \cdot 1000 + 7 \cdot 100 + 2 \cdot 10 + 5$$

$$\displaystyle \text{Romanos:}\ \text{una letra menor } a \text{la izquierda resta } (IV = 4, XC = 90)$$


### Otro ejemplo

MCMXCIV = 1000 + (1000 − 100) + (100 − 10) + (5 − 1) = 1994.

### Ejercicios propuestos
1. Escribe 2026 en números romanos.
2. ¿Qué número es XLVIII?
3. Descompón 30 508 en forma polinómica.

<details><summary>Ver respuestas</summary>

1. MMXXVI
2. 48
3. $3 \cdot 10\,000 + 5 \cdot 100 + 8$

</details>

### Problema de autoevaluación
¿Qué valor tiene la cifra 6 en el número 365 214?
- A) 6
- B) 6000
- C) 60 000
- D) 600 000

<details><summary>Ver respuesta</summary>

**C**. El 6 está en las decenas de mil: 60 000.

</details>
