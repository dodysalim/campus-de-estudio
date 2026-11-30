**Automatización e Ingeniería con IA · AU3**

# AU3.1 · Arquitectura de una aplicación con LLM

### Explicado fácil
El modelo es solo el motor: alrededor necesitas chasis, frenos, tablero y mecánico.

### Desarrollo
Componentes de una aplicación con LLM: interfaz, **API** (backend), orquestación del prompt, **recuperación (RAG)**, herramientas, memoria, validación de salidas, caché, observabilidad, evaluaciones y control de costos. Decisiones: proveedor y modelo (calidad, latencia, costo), **enrutamiento de modelos** (el pequeño para tareas fáciles, el grande para difíciles) y *fallback* ante fallos del proveedor.

### Fórmulas y reglas

```
API
orquestación
RAG
herramientas
caché
validación
enrutamiento de modelos
fallback
observabilidad
```


### Otro ejemplo

```
Petición → autenticación y límites
→ clasificador barato decide: ¿simple o compleja?
→ (compleja) recuperar contexto + modelo potente
→ validar JSON y políticas
→ responder en streaming
→ guardar traza, costo y feedback
```

### Ejercicios
1. ¿Para qué sirve un fallback?
2. ¿Qué se versiona además del código?
3. ¿Por qué un modo degradado?

<details><summary>Ver respuestas</summary>

1. Tener una alternativa si falla el proveedor
2. Prompts y modelos
3. Para seguir funcionando de forma limitada ante fallos

</details>

### Pregunta de práctica
¿Qué es el enrutamiento de modelos?
- A) Un lenguaje
- B) Cambiar de red
- C) Elegir el modelo según la complejidad de la tarea
- D) Un tipo de base de datos

<details><summary>Ver respuesta</summary>

**C**. Ahorra costo y latencia.

</details>
