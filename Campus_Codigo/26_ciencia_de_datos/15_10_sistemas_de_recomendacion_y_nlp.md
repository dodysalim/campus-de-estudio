**Ciencia de Datos · 15**

# 15.10 · Sistemas de recomendación y NLP

### Explicado fácil
Las recomendaciones funcionan como un amigo que te conoce: «a quienes les gustó esta película también les gustó esta otra». El procesamiento de lenguaje enseña a las máquinas a leer: detectar si una reseña es positiva, traducir o resumir.

### Explicación completa
Recomendación: filtrado colaborativo (usuarios parecidos compran cosas parecidas) y basado en contenido (productos parecidos a los que te gustan). NLP: procesar texto. Pasos clásicos: tokenizar, limpiar, vectorizar (bolsa de palabras, TF-IDF) y clasificar; hoy se usan embeddings y transformers.

### Fórmulas y reglas

$$\displaystyle TF - \mathrm{IDF} = \text{frecuencia del término } \times \log\left(\frac{N}{\text{documentos que lo contienen}}\right)$$


### Ejemplo

```
Análisis de sentimiento de reseñas: «excelente servicio» → positivo; «nunca llegó» → negativo.
```

### Pregunta de práctica
Netflix recomienda una serie porque usuarios con gustos parecidos a los tuyos la vieron. Es filtrado:
- A) Basado en contenido
- B) Colaborativo
- C) Aleatorio
- D) Por reglas

<details><summary>Ver respuesta</summary>

**B**. Se basa en usuarios similares.

</details>
