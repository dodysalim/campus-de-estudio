**IA Generativa · GA1**

# GA1.1 · Qué es la IA generativa y un modelo de lenguaje

### Explicado fácil
Es como un autocompletado gigante: leyó enormes cantidades de texto y aprendió qué palabra suele venir después. De ahí sale la capacidad de redactar, resumir, traducir y programar.

### Desarrollo
La **IA generativa** crea contenido nuevo (texto, imagen, audio, video, código). Un **modelo de lenguaje grande (LLM)** predice el **siguiente token** dado el contexto. Se entrena en tres etapas: **preentrenamiento** (predecir texto a gran escala) → **ajuste fino supervisado** (seguir instrucciones) → **alineación** (preferencias humanas, seguridad).

Limitaciones: puede **alucinar** (afirmar con seguridad algo falso), tiene una **fecha de corte** de conocimiento y no «sabe» lo que no está en su contexto. Úsalo como asistente cuyo trabajo se verifica, no como fuente infalible.

### Fórmulas y reglas

```
LLM
siguiente token
preentrenamiento → ajuste fino → alineación
alucinación
fecha de corte
```


### Otro ejemplo

```
Entrada: «La capital de Ecuador es»
Modelo: calcula probabilidades del siguiente token
  «Quito» 0,96 · «Guayaquil» 0,02 · …
Salida: «Quito»  (se repite token a token)
```

### Ejercicios
1. ¿Qué es una alucinación?
2. ¿Qué es RLHF?
3. ¿Por qué el modelo tiene fecha de corte?

<details><summary>Ver respuestas</summary>

1. Una afirmación falsa dicha con seguridad
2. Aprendizaje por refuerzo con retroalimentación humana
3. Porque solo vio datos hasta cierta fecha

</details>

### Pregunta de práctica
¿Qué hace básicamente un LLM?
- A) Busca en internet
- B) Ejecuta código
- C) Guarda archivos
- D) Predice el siguiente token

<details><summary>Ver respuesta</summary>

**D**. Genera token por token.

</details>
