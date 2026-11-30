**Teoría de Conjuntos · TC3**

# TC3.3 · Conjuntos en la práctica: Python, SQL, probabilidad y datos

### Idea intuitiva
Los conjuntos están en todas partes: filtrar clientes, unir tablas, calcular probabilidades.

### Desarrollo
**Conjuntos en la práctica.**

- **Programación:** `set` en Python (`|`, `&`, `-`, `^`), `HashSet` en Java.
- **Bases de datos:** `UNION`, `INTERSECT`, `EXCEPT` y `JOIN` son operaciones de conjuntos.
- **Probabilidad:** los sucesos son subconjuntos de $\Omega$ y $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.
- **Datos:** cohortes, usuarios activos en dos periodos, filtros.
- **Lógica difusa:** pertenencia con grados entre $0$ y $1$. **Álgebra booleana:** la misma estructura con $0/1$.

**Ejemplo resuelto.** Clientes de enero $\{$Ana, Luis, Eva$\}$ y de febrero $\{$Luis, Eva, Raúl$\}$. Fieles (ambos meses): $\{$Luis, Eva$\}$. Nuevos: febrero $-$ enero $=\{$Raúl$\}$. Perdidos: enero $-$ febrero $=\{$Ana$\}$.

#### 💬 Conversación de estudio: «Infinitos de distinto tamaño»

**Profesor Rafael:** ¿Hay más números naturales o pares?

**Estudiante Elena:** Parece que más naturales, pero n ↦ 2n es una biyección: tienen el mismo tamaño, ambos numerables.

**Rafael:** ¿Y los reales?

**Elena:** Cantor demostró con su argumento diagonal que no se pueden listar: son no numerables, un infinito mayor.

**Rafael:** Y una relación de equivalencia, ¿qué hace?

**Elena:** Reflexiva, simétrica y transitiva: parte el conjunto en clases, una partición.

### Resultados y fórmulas

- Python: | & - ^
- SQL: UNION / INTERSECT / EXCEPT
$$\displaystyle P(A \cup B) = P(A) + P(B) - P(A \cap B)$$


### Otro ejemplo

Ejemplo de uso:
• Clientes enero  = {Ana, Luis, Eva}
• Clientes febrero = {Luis, Eva, Raúl}
• Fieles (ambos meses)  = enero ∩ febrero = {Luis, Eva}
• Nuevos en febrero     = febrero − enero  = {Raúl}
• Perdidos              = enero − febrero  = {Ana}

### Ejercicios propuestos
1. ¿Qué operador de Python da la diferencia?
2. ¿Qué es un suceso en probabilidad?
3. ¿Qué es UNION en SQL?

<details><summary>Ver respuestas</summary>

1. -
2. Un subconjunto del espacio muestral
3. La unión de resultados

</details>

### Problema de autoevaluación
En SQL, INTERSECT equivale a…
- A) Unión
- B) Diferencia
- C) Producto cartesiano
- D) Intersección de conjuntos

<details><summary>Ver respuesta</summary>

**D**. Filas presentes en ambos resultados.

</details>
