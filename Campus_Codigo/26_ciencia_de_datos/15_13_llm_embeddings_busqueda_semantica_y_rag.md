**Ciencia de Datos · 15**

# 15.13 · LLM, embeddings, búsqueda semántica y RAG

### Explicado fácil
Un modelo de lenguaje grande como Claude aprendió de muchísimo texto a predecir la siguiente palabra. Los embeddings convierten frases en coordenadas: las de significado parecido quedan cerca. RAG es como un estudiante con libro abierto: antes de responder, busca la página correcta.

### Explicación completa
Los modelos de lenguaje grandes (LLM) como Claude se entrenan con enormes cantidades de texto para predecir el siguiente token. Un embedding convierte un texto en un vector: textos de significado parecido quedan cerca. RAG (Retrieval-Augmented Generation): busca documentos relevantes con embeddings y se los da al LLM para que responda con información actualizada y propia.

### Fórmulas y reglas

$$\displaystyle \text{Similitud coseno}(a, b) = a \cdot \frac{b}{|a||b|}$$


### Ejemplo

```
Chatbot de la universidad con RAG: busca en el reglamento los artículos sobre matrícula y el LLM responde citándolos.
```

### Pregunta de práctica
¿Qué técnica permite que un LLM responda usando documentos de tu empresa sin reentrenarlo?
- A) Overfitting
- B) RAG
- C) PCA
- D) Normalización

<details><summary>Ver respuesta</summary>

**B**. Recupera contexto y lo agrega al prompt.

</details>
