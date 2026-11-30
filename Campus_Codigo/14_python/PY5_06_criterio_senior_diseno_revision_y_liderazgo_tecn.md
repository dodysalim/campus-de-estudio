**Python · PY5**

# PY5.6 · Criterio senior: diseño, revisión y liderazgo técnico

### Explicado fácil
Ser senior no es saber más sintaxis: es tomar buenas decisiones, explicarlas, anticipar problemas y hacer mejores a los demás. Un senior piensa en las personas que leerán el código dentro de un año.

### Desarrollo
**Qué distingue a un senior.** Diseña sistemas **modulares y simples**; escribe código legible y probado; hace revisiones de código constructivas (explica el porqué y propone alternativas); documenta decisiones con **ADR**; estima y gestiona riesgos; elige la tecnología adecuada, no la de moda; mide con métricas (latencia, errores, costos); gestiona la deuda técnica de forma consciente y mentoriza.

**Preguntas de diseño.** ¿Qué pasa si crece $100$ veces? ¿Y si falla este servicio? ¿Cómo se prueba? ¿Cómo se despliega y se revierte? ¿Cómo lo observo (logs, métricas, trazas)?

#### 💬 Conversación de estudio: «Python profesional»

**Arquitecta Verónica:** Medimos antes de optimizar, con cProfile; empaquetamos el proyecto y usamos logging y configuración por entorno.

**Dev Esteban:** ¿Y si hago una API?

**Verónica:** FastAPI con validación de entrada mediante Pydantic. Y no dejes secretos en el código.

**Esteban:** ¿Y el criterio senior?

**Verónica:** Escribir código que otros puedan mantener y revisar con respeto el de los demás.

### Fórmulas y reglas

```python
ADR
code review
deuda técnica
SLAs/SLOs
observabilidad
mentoría
simplicidad
```


### Otro ejemplo

```
Lista de revisión de código (checklist):
☐ ¿Resuelve el problema y tiene pruebas?
☐ ¿Los nombres explican la intención?
☐ ¿Maneja errores y casos límite?
☐ ¿Hay riesgos de seguridad o de rendimiento?
☐ ¿Es simple de leer y de cambiar?
☐ ¿Se puede desplegar y revertir sin riesgo?
☐ ¿Está documentado lo que no es obvio?
```

### Ejercicios
1. ¿Qué buscas en una buena revisión de código?
2. ¿Qué es la deuda técnica?
3. ¿Cómo ayuda un senior al equipo?

<details><summary>Ver respuestas</summary>

1. Corrección, claridad, pruebas, seguridad y mantenibilidad
2. El costo futuro de atajos tomados hoy
3. Mentorizando, revisando y compartiendo criterio

</details>

### Pregunta de práctica
¿Qué documenta un ADR?
- A) Las contraseñas
- B) Errores de sintaxis
- C) Decisiones de arquitectura y su razón
- D) El horario del equipo

<details><summary>Ver respuesta</summary>

**C**. Es un registro de decisiones técnicas y su contexto.

</details>
