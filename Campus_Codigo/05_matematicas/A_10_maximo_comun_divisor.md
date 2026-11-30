**Matemáticas · A**

# A.10 · Máximo común divisor

### Idea intuitiva
Tienes 12 peras y 18 manzanas y quieres armar canastas iguales, lo más grandes posible, sin que sobre fruta. ¿Cuántas canastas? 6, el número más grande que divide a 12 y a 18. Cada canasta lleva 2 peras y 3 manzanas. Eso es el MCD.

### Desarrollo
**Definición.** El **máximo común divisor** $\operatorname{MCD}(a,b)$ es el mayor entero que divide a ambos. Dos números son *primos entre sí* si su MCD es $1$.

**Método 1: factorización.** Se toman los primos comunes con el **menor** exponente.

**Método 2: algoritmo de Euclides.** Se apoya en la propiedad

$$\operatorname{MCD}(a,b)=\operatorname{MCD}(b,\ a \bmod b),$$

y se repite hasta que el resto sea $0$; el último divisor es el MCD. Funciona porque cualquier divisor común de $a$ y $b$ divide también a $a-qb=r$, y viceversa.

**Ejemplo resuelto.** $\operatorname{MCD}(84,126)$:

$$126=84\cdot1+42,\qquad 84=42\cdot2+0\ \Rightarrow\ \operatorname{MCD}=42 .$$

Por factorización: $84=2^2\cdot3\cdot7$ y $126=2\cdot3^2\cdot7$; comunes con menor exponente: $2\cdot3\cdot7=42$ ✓.

**Aplicación.** Cortar dos tiras de $84$ cm y $126$ cm en trozos iguales, lo más largos posible: cada trozo mide $42$ cm.

### Resultados y fórmulas

$$\displaystyle \mathrm{MCD} = \text{factores comunes con menor exponente}$$


### Otro ejemplo

$$\displaystyle \mathrm{MCD}(84, 126): 84 = 2^{2} \cdot 3 \cdot 7$$

$$\displaystyle 126 = 2 \cdot 3^{2} \cdot 7 \to \mathrm{MCD} = 2 \cdot 3 \cdot 7 = 42$$

Euclides: 126 ÷ 84 = 1 r42;

$$\displaystyle 84 \div 42 = 2 r0 \to 42$$

### Ejercicios propuestos
1. Calcula MCD(150, 225).
2. Calcula MCD(36, 60, 84).
3. Dos números son primos entre sí si su MCD es...

<details><summary>Ver respuestas</summary>

1. 75
2. 12
3. 1

</details>

### Problema de autoevaluación
Se quieren cortar dos varillas de 48 cm y 72 cm en trozos iguales del mayor tamaño posible. ¿Cuánto mide cada trozo?
- A) 12 cm
- B) 24 cm
- C) 36 cm
- D) 144 cm

<details><summary>Ver respuesta</summary>

**B**. MCD(48, 72) $= 24$.

</details>
