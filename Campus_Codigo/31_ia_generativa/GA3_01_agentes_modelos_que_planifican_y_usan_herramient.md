**IA Generativa · GA3**

# GA3.1 · Agentes: modelos que planifican y usan herramientas

### Explicado fácil
Un asistente que no solo responde, sino que decide pasos: busca, calcula, consulta la agenda, revisa el resultado y vuelve a intentar.

### Desarrollo
Un **agente** es un bucle: observar → razonar/planificar → actuar con una herramienta → observar el resultado → repetir hasta cumplir el objetivo. Patrones: **ReAct**, planificar y ejecutar, reflexión (autocrítica) y multiagente. Elementos: memoria, herramientas (incluidas las expuestas por **MCP**), límite de pasos y **aprobación humana** para acciones sensibles. Más autonomía implica más riesgo: empieza con tareas acotadas y permisos mínimos.

### Fórmulas y reglas

```
bucle del agente
ReAct
memoria
multiagente
límite de pasos
aprobación humana
MCP
```


### Otro ejemplo

```
Objetivo: «Reserva una sala para mañana a las 10»
1. Pensar: necesito ver disponibilidad → herramienta consultar_agenda()
2. Observar: sala B libre
3. Pensar: reservar → herramienta reservar(sala='B', hora='10:00')   [pide aprobación]
4. Responder: «Reservé la sala B a las 10:00».
```

### Ejercicios
1. ¿Qué es ReAct?
2. ¿Qué es la inyección de prompts?
3. ¿Qué es MCP?

<details><summary>Ver respuestas</summary>

1. Alternar razonamiento y acciones con herramientas
2. Instrucciones maliciosas escondidas en el contenido que lee el agente
3. Un protocolo estándar para conectar herramientas a los modelos

</details>

### Pregunta de práctica
¿Qué control es clave para acciones irreversibles de un agente?
- A) Más tokens
- B) Aprobación humana
- C) Quitar herramientas de lectura
- D) Más temperatura

<details><summary>Ver respuesta</summary>

**B**. El humano confirma lo sensible.

</details>
