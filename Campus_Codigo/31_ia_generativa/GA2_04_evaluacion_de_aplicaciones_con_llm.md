**IA Generativa · GA2**

# GA2.4 · Evaluación de aplicaciones con LLM

### Explicado fácil
No basta con 'parece que funciona': necesitas un examen fijo con preguntas y respuestas esperadas para saber si mejoraste o empeoraste.

### Desarrollo
Crea un **conjunto de evaluación** (*golden set*) con casos reales y respuestas esperadas. Métricas según la tarea: exactitud exacta, F1, cumplimiento de formato, **fidelidad al contexto** (*groundedness*), relevancia de la recuperación (recall@k) y «LLM como juez» con una rúbrica clara (verificada contra juicio humano). Ejecuta las pruebas de **regresión** antes de cada cambio de prompt o modelo y revisa las trazas de los fallos.

#### 💬 Conversación de estudio: «Prompts y RAG»

**Ingeniera Paola:** Un buen prompt indica el rol, la tarea, el contexto y el formato de la respuesta.

**Dev Andrés:** Quiero que responda con los manuales de mi empresa.

**Paola:** Entonces RAG: divides los documentos, calculas embeddings, buscas los fragmentos más cercanos a la pregunta y los pasas al modelo como contexto.

**Andrés:** ¿Y si necesito datos estructurados?

**Paola:** Pides salida en JSON y usas llamadas a funciones. Y evalúas con un conjunto de preguntas de prueba para detectar errores o invenciones.

### Fórmulas y reglas

```
golden set
groundedness
recall@k
LLM como juez
pruebas de regresión
trazas
```


### Otro ejemplo

```
Evaluación de un asistente RAG:
• 100 preguntas reales con respuesta esperada y fuente
• recall@5 de la recuperación: ¿está el fragmento correcto?
• Fidelidad: ¿cada afirmación está en el contexto?
• Formato JSON válido: 100 %
• Latencia p95 < 3 s · Costo < $0,01 por consulta
```

### Ejercicios
1. ¿Qué mide la fidelidad (groundedness)?
2. ¿Qué riesgo tiene el LLM como juez?
3. ¿Qué es recall@k en RAG?

<details><summary>Ver respuestas</summary>

1. Si la respuesta se apoya en el contexto dado
2. Sesgos; hay que calibrarlo con humanos
3. Si el fragmento correcto está entre los k recuperados

</details>

### Pregunta de práctica
¿Qué es un golden set?
- A) Un conjunto fijo de casos con resultados esperados
- B) Un modelo de oro
- C) Un tipo de GPU
- D) Un dataset de imágenes

<details><summary>Ver respuesta</summary>

**A**. Sirve para medir mejoras y regresiones.

</details>
