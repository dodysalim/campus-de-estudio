**Matemáticas · 11**

# 11.8 · Matemática discreta y teoría de grafos

### Idea intuitiva
Un grafo es un mapa de puntos unidos por líneas: ciudades y carreteras, personas y amistades, páginas web y enlaces. Con grafos tu GPS encuentra la ruta más corta y las redes sociales te sugieren amigos.

### Desarrollo
**Definiciones.** Un **grafo** tiene vértices (nodos) y aristas (conexiones); puede ser dirigido o no, con pesos o sin ellos. El **grado** de un vértice es el número de aristas que lo tocan. Un **árbol** es un grafo conexo sin ciclos.

$$\sum_v\deg(v)=2\cdot\#\text{aristas},\qquad \text{un árbol con }n\text{ vértices tiene }n-1\text{ aristas}.$$

**Aplicación.** Google Maps modela las calles como un grafo con pesos (distancias o tiempos) y busca el camino más corto con el algoritmo de Dijkstra.

#### 💬 Conversación de estudio: «Más allá del cálculo»

**Profesor Emilio:** Define i.

**Estudiante Valentina:** i² = −1, y un número complejo es a + bi.

**Emilio:** ¿Para qué sirven?

**Valentina:** Para las raíces de x² + 1 = 0, y en señales, circuitos y vibraciones.

**Emilio:** ¿Y las cadenas de Markov?

**Valentina:** Modelan sistemas que pasan de un estado a otro con probabilidades que solo dependen del estado actual, como el clima o PageRank.

### Resultados y fórmulas

$$\displaystyle \sum \text{grados } = 2 \times \text{número de aristas}$$
- Árbol con n vértices tiene n − 1 aristas


### Otro ejemplo

Google Maps modela calles como un grafo con pesos (distancias o tiempos) y busca el camino más corto.

### Problema de autoevaluación
Un árbol con 10 vértices tiene:
- A) 10 aristas
- B) 9 aristas
- C) 11 aristas
- D) 45 aristas

<details><summary>Ver respuesta</summary>

**B**. $n - 1 = 9$.

</details>
