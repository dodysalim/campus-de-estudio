**Matemáticas · 8**

# 8.7 · Probabilidad total y teorema de Bayes

### Idea intuitiva
Bayes responde «dado que pasó esto, ¿cuál fue la causa probable?». Si un test da positivo, ¿qué tan probable es estar enfermo? Depende mucho de qué tan común es la enfermedad. Un árbol de ramas con probabilidades lo hace muy fácil.

### Desarrollo
**Teoremas.** Si $B_1,B_2,\ldots$ dividen el espacio (partición):

$$P(A)=\sum_iP(A\mid B_i)P(B_i)\ \text{(total)},\qquad P(B_i\mid A)=\frac{P(A\mid B_i)P(B_i)}{P(A)}\ \text{(Bayes)}.$$

**Ejemplo resuelto.** La máquina 1 hace el $60\%$ de las piezas ($2\%$ defectuosas) y la 2 el $40\%$ ($5\%$ defectuosas):

$$P(D)=0{,}6\cdot0{,}02+0{,}4\cdot0{,}05=0{,}032,\qquad P(M_2\mid D)=\frac{0{,}4\cdot0{,}05}{0{,}032}=0{,}625 .$$

**Observación.** Bayes invierte la condición: de «$P(\text{defectuosa}\mid\text{máquina})$» a «$P(\text{máquina}\mid\text{defectuosa})$».

### Resultados y fórmulas

$$\displaystyle P(A) = \sum P(A|B_{i}) \cdot P(B_{i})$$

$$\displaystyle P(B_{i}|A) = P(A|B_{i}) \cdot \frac{P(B_{i})}{P(A)}$$


### Otro ejemplo

Máquina 1 hace el 60% de piezas con 2% defectuosas;

máquina 2 el 40% con 5%.

P(defectuosa) = 0,6·0,02 + 0,4·0,05 = 0,032.

P(M2|defectuosa) = 0,02/0,032 = 0,625.

### Problema de autoevaluación
Una enfermedad afecta al 1%. Un test detecta al 90% de enfermos y da falso positivo al 10% de sanos. Si das positivo, la probabilidad de estar enfermo es aproximadamente:
- A) 90%
- B) 8,3%
- C) 50%
- D) 1%

<details><summary>Ver respuesta</summary>

**B**. P(+) = 0,01·0,9 + 0,99·0,1 = 0,108. P(E|+) = 0,009/0,108 ≈ 0,083.

</details>
