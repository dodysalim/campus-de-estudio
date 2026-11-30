**Matemáticas · 8**

# 8.6 · Probabilidad condicionada e independencia

### Idea intuitiva
La probabilidad condicionada cambia cuando tienes información. Si sabes que la fruta que sacaron es roja, ya no puede ser una pera verde. Dos sucesos son independientes cuando saber uno no cambia el otro, como lanzar dos monedas.

### Desarrollo
**Definición.** La probabilidad de $A$ sabiendo que ocurrió $B$ es

$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}\qquad(P(B)>0).$$

$A$ y $B$ son **independientes** si $P(A\cap B)=P(A)P(B)$ (saber $B$ no cambia la probabilidad de $A$).

**Ejemplo resuelto.** Urna con $3$ rojas y $2$ azules; se sacan $2$ sin reposición. $P(\text{ambas rojas})=\frac35\cdot\frac24=\frac3{10}$ (la segunda extracción depende de la primera).

### Resultados y fórmulas

$$\displaystyle P(A|B) = \frac{P(A \cap B)}{P(B)}$$

$$\displaystyle \text{Independientes:}\ P(A \cap B) = P(A) \cdot P(B)$$


### Otro ejemplo

Una urna con 3 rojas y 2 azules;

se sacan 2 sin reposición.

P(ambas rojas) = 3/5 · 2/4 = 3/10.

### Problema de autoevaluación
Se lanza una moneda 3 veces. ¿Cuál es la probabilidad de 3 caras?
- A) 1/3
- B) 1/6
- C) 1/8
- D) 3/8

<details><summary>Ver respuesta</summary>

**C**. Son independientes: (1/2)³ = 1/8.

</details>
