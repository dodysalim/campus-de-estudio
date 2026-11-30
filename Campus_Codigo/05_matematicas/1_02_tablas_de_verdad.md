**Matemáticas · 1**

# 1.2 · Tablas de verdad

### Idea intuitiva
Una tabla de verdad prueba todas las combinaciones posibles, como probar todas las llaves de un llavero. Con 2 frases hay 4 combinaciones (V-V, V-F, F-V, F-F); con 3 frases, 8. Cada frase nueva duplica las filas.

### Desarrollo
**Definición.** La **tabla de verdad** de una fórmula lista su valor para todas las combinaciones de valores de sus variables: con $n$ proposiciones simples hay $2^n$ filas. Una **tautología** es V siempre; una **contradicción**, F siempre; en otro caso es una **contingencia**.

**Equivalencia útil.** $p\to q\ \equiv\ \neg p\vee q$.

**Ejemplo resuelto.** Para $p\vee\neg p$:

| $p$ | $\neg p$ | $p\vee\neg p$ |
|---|---|---|
| V | F | V |
| F | V | V |

Es una **tautología** (ley del tercero excluido).

**Aplicación.** Dos fórmulas son *equivalentes* si sus tablas coinciden fila por fila; así se demuestran las leyes de De Morgan: $\neg(p\wedge q)\equiv\neg p\vee\neg q$.

### Resultados y fórmulas

$$\displaystyle \text{Número de filas } = 2^{n}$$

$$\displaystyle p \to q \equiv \neg p \vee q$$


### Otro ejemplo

Para p ∨ ¬p: si p=V → V;

$$\displaystyle \text{si } p = F \to V$$

Es una tautología.

### Problema de autoevaluación
¿Cuántas filas tiene la tabla de verdad de una fórmula con 4 proposiciones?
- A) 8
- B) 12
- C) 16
- D) 32

<details><summary>Ver respuesta</summary>

**C**. $2^{4} = 16$.

</details>
