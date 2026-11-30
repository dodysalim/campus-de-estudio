**Matemáticas · A**

# A.15 · Números decimales y fracción generatriz

### Idea intuitiva
Un decimal es otra forma de escribir una fracción: 0,5 es la mitad (1/2), 0,25 es un cuarto. Algunos decimales se repiten sin fin, como 0,333…, que es 1/3: repartir 1 manzana entre 3 nunca da exacto, siempre sobra un poquito.

### Desarrollo
**Definición.** Un número decimal es **exacto** si tiene finitas cifras y **periódico** si un grupo de cifras (el *período*) se repite indefinidamente. La **fracción generatriz** es la fracción cuyo desarrollo decimal es ese número.

**Reglas.**

$$0{,}\overline{p}=\frac{p}{9\ldots9}\ \text{(tantos 9 como cifras tiene } p),\qquad 0{,}a\overline{p}=\frac{\overline{ap}-a}{9\ldots90\ldots0}.$$

**Demostración (caso puro).** Sea $x=0{,}\overline{45}$. Entonces $100x=45{,}\overline{45}$ y restando, $99x=45$, de donde $x=\frac{45}{99}=\frac5{11}$. El mismo truco (multiplicar por $10^k$ y restar) justifica todas las reglas.

**Ejemplo resuelto (mixto).** $2{,}1\overline{3}$: sea $x=2{,}1333\ldots$ Entonces $100x=213{,}33\ldots$ y $10x=21{,}33\ldots$; restando, $90x=192$, es decir $x=\frac{192}{90}=\frac{32}{15}$ ✓.

**Dato.** Una fracción irreducible $\frac ab$ tiene decimal exacto si y solo si los únicos primos de $b$ son $2$ y $5$.

### Resultados y fórmulas

$$\displaystyle \text{Puro:}\ \frac{\text{período}}{99...9} (\text{tantos } 9 \text{como cifras del período})$$
- Mixto: (número sin coma − parte no periódica)/(9...90...0)


### Otro ejemplo

0,45̅ (45 se repite) = 45/99 = 5/11.

2,13̅ (3 se repite) = 2 + (13 − 1)/90 = 2 + 2/15 = 32/15.

### Ejercicios propuestos
1. Generatriz de 0,125.
2. Generatriz de 0,27̅ (27 periódico).
3. Generatriz de 0,83̅ (solo el 3 periódico).

<details><summary>Ver respuestas</summary>

1. 1/8
2. 3/11
3. 5/6

</details>

### Problema de autoevaluación
¿Cuál es la fracción generatriz de 0,6̅ (6 periódico)?
- A) 3/5
- B) 6/10
- C) 2/3
- D) 1/6

<details><summary>Ver respuesta</summary>

**C**. 6/9 = 2/3.

</details>
