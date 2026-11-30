**IA Generativa · GA3**

# GA3.2 · Ajuste fino (fine-tuning), LoRA y cuándo usarlo

### Explicado fácil
Antes de reentrenar a un empleado por meses, prueba darle mejores instrucciones y manuales. El ajuste fino se usa cuando eso no basta.

### Desarrollo
Orden recomendado: **1) mejorar el prompt → 2) añadir RAG → 3) ajuste fino**. El ajuste fino enseña **estilo, formato o tareas específicas** con ejemplos de entrada/salida de alta calidad (cientos a miles); no es la forma adecuada de «cargar conocimiento» que cambia. Técnicas eficientes: **LoRA/QLoRA**, que entrenan pocos parámetros adicionales. Riesgos: olvido catastrófico y ejemplos de mala calidad (el modelo aprende los errores).

### Fórmulas y reglas

```
prompt → RAG → fine-tuning
LoRA / QLoRA
calidad de ejemplos
olvido catastrófico
```


### Otro ejemplo

```
¿Cuándo hacer fine-tuning?
✔ Formato o tono muy específico y constante
✔ Tarea repetitiva con muchos ejemplos etiquetados
✔ Necesidad de un modelo pequeño y barato con buen desempeño
✘ Para añadir conocimiento cambiante → mejor RAG
```

### Ejercicios
1. ¿Qué se prueba antes del fine-tuning?
2. ¿Qué es olvido catastrófico?
3. ¿Es buen método para conocimiento cambiante?

<details><summary>Ver respuestas</summary>

1. Mejores prompts y RAG
2. Perder capacidades previas al ajustar
3. No, mejor RAG

</details>

### Pregunta de práctica
¿Qué ventaja da LoRA?
- A) Quita sesgos
- B) Elimina el preentrenamiento
- C) Entrena pocos parámetros adicionales con menos costo
- D) Aumenta la ventana

<details><summary>Ver respuesta</summary>

**C**. Ajuste eficiente en parámetros.

</details>
