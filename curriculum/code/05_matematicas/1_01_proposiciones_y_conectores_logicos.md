**Matemáticas · 1**

# 1.1 · Proposiciones y conectores lógicos

### Idea intuitiva
Una proposición es una frase que puede ser verdad o mentira, como «hoy llueve». Los conectores las unen: con «y» las dos deben ser ciertas («llevo paraguas y botas»); con «o» basta una («como pera o manzana»). «Si… entonces» es una promesa: solo se rompe si se cumple la condición y no cumples lo prometido.

### Desarrollo
**Definición.** Una **proposición** es un enunciado que es verdadero (V) o falso (F), pero no ambos. Los **conectores** forman proposiciones compuestas:

| Conector | Símbolo | Se lee | Es verdadera cuando… |
|---|---|---|---|
| Negación | $\neg p$ | no $p$ | $p$ es F |
| Conjunción | $p\wedge q$ | $p$ y $q$ | ambas son V |
| Disyunción | $p\vee q$ | $p$ o $q$ | al menos una es V |
| Condicional | $p\to q$ | si $p$ entonces $q$ | no ocurre ($p$ V y $q$ F) |
| Bicondicional | $p\leftrightarrow q$ | $p$ si y solo si $q$ | $p$ y $q$ tienen el mismo valor |

**Ejemplo resuelto.** Sea $p$: «Llueve» (V) y $q$: «Hace frío» (F). Entonces $p\wedge q=F$, $p\vee q=V$, $p\to q=F$, $\neg p=F$.

**Observación.** Una promesa condicional solo se rompe si se cumple la condición y no se cumple lo prometido; por eso $F\to q$ es siempre V.

### Resultados y fórmulas

$$\displaystyle p \wedge q \text{es } V \text{solo si ambas son } V$$

$$\displaystyle p \vee q \text{es } F \text{solo si ambas son } F$$

$$\displaystyle p \to q \text{es } F \text{solo si } p \text{es } V \text{y } q \text{es } F$$


### Otro ejemplo

p: «Llueve» (V), q: «Hace frío» (F).

$$\displaystyle p \wedge q = F$$

$$\displaystyle p \vee q = V$$

$$\displaystyle p \to q = F$$

$$\displaystyle \neg p = F$$

### Problema de autoevaluación
Si p es verdadera y q es falsa, ¿cuál es el valor de (p → q) ∨ ¬q?
- A) Verdadero
- B) Falso
- C) No se puede saber
- D) Depende de p

<details><summary>Ver respuesta</summary>

**A**. $p \to q = F$, pero ¬q = V. F ∨ V = Verdadero.

</details>
