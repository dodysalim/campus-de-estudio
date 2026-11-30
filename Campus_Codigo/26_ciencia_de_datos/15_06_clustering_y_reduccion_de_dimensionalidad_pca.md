**Ciencia de Datos · 15**

# 15.6 · Clustering y reducción de dimensionalidad (PCA)

### Explicado fácil
K-means agrupa sin que nadie le diga los grupos: pones k centros al azar, cada punto se va con el centro más cercano, el centro se mueve al medio de su grupo, y se repite. PCA resume muchas columnas en pocas, como describir una fruta solo con «tamaño» y «dulzor» en vez de 20 medidas.

### Explicación completa
K-means agrupa datos en k clusters: asigna cada punto al centroide más cercano y recalcula centroides hasta estabilizarse. El método del codo ayuda a elegir k. PCA reduce muchas variables a pocas componentes que conservan la mayor varianza posible (usa vectores propios).

### Fórmulas y reglas

$$\displaystyle \text{Inercia } = \sum \text{distancia}^{2} \text{de cada punto } a \text{su centroide}$$


### Ejemplo

```
Segmentar 10 000 clientes en 4 grupos según compras y frecuencia para campañas distintas.
```

### Pregunta de práctica
En K-means, el número k representa:
- A) El número de variables
- B) El número de clusters
- C) El número de iteraciones
- D) El número de vecinos

<details><summary>Ver respuesta</summary>

**B**. k = cantidad de grupos.

</details>
