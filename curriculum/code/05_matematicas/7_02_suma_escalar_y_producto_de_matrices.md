**Matemáticas · 7**

# 7.2 · Suma, escalar y producto de matrices

### Idea intuitiva
Sumar matrices es sumar casilla por casilla. Multiplicarlas es distinto: cada fila de la primera se multiplica con cada columna de la segunda, como calcular el precio total de varias compras multiplicando cantidades por precios.

### Desarrollo
**Definiciones.** Suma: elemento a elemento (mismo tamaño). Escalar: $kA$ multiplica cada elemento. **Producto** $AB$: solo si las columnas de $A$ igualan las filas de $B$; el elemento $(i,j)$ es la fila $i$ de $A$ por la columna $j$ de $B$:

$$(AB)_{ij}=\sum_{k}a_{ik}b_{kj},\qquad (m\times n)(n\times p)=(m\times p).$$

El producto **no es conmutativo**: en general $AB\neq BA$.

**Ejemplo resuelto.**

$$\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5\\6\end{pmatrix}=\begin{pmatrix}1\cdot5+2\cdot6\\3\cdot5+4\cdot6\end{pmatrix}=\begin{pmatrix}17\\39\end{pmatrix}.$$

### Resultados y fórmulas

$$\displaystyle \left(A \cdot B\right)_{ij} = \sum _{k} a_{ik} \cdot b_{kj}$$

$$\displaystyle (m \times n) \cdot (n \times p) = (m \times p)$$


### Otro ejemplo

[[1, 2], [3, 4]]·[[5], [6]] = [[1·5 + 2·6], [3·5 + 4·6]] = [[17], [39]].

### Problema de autoevaluación
Si A es $2 \times 3$ y B es $3 \times 5$, ¿qué tamaño tiene $A \cdot B$?
- A) $2 \times 5$
- B) $3 \times 3$
- C) $5 \times 2$
- D) No se puede

<details><summary>Ver respuesta</summary>

**A**. $(2 \times 3)(3 \times 5) = 2 \times 5$.

</details>
