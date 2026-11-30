**IA Generativa · GA3**

# GA3.4 · Seguridad, ética y cumplimiento de la IA generativa

### Explicado fácil
Una herramienta poderosa necesita reglas: no todo lo que el modelo puede hacer debe hacerlo.

### Desarrollo
Riesgos: alucinaciones, filtración de datos, **inyección de prompts** (directa e indirecta: instrucciones escondidas en documentos o páginas web), *jailbreaks*, sesgos, uso indebido, dependencia excesiva, propiedad intelectual y privacidad. **Defensa en capas:** filtrar entradas y salidas, aislar instrucciones de datos, **mínimo privilegio** en herramientas, *red teaming*, registro y auditoría. Cumple la normativa aplicable (por ejemplo, la Ley de IA de la UE y las leyes de protección de datos).

#### 💬 Conversación de estudio: «Agentes y ética»

**Líder Diego:** Un agente es un modelo que planifica y usa herramientas: busca, calcula y llama a APIs, repitiendo hasta cumplir el objetivo.

**Ingeniera Carla:** ¿Cuándo hago fine-tuning?

**Diego:** Para ajustar estilo o formato; con LoRA se entrena una fracción pequeña de parámetros. Para conocimiento que cambia, suele convenir RAG.

**Carla:** ¿Y los riesgos?

**Diego:** Sesgos, privacidad, derechos de autor y mal uso. Hay que evaluar, poner límites y mantener supervisión humana.

### Fórmulas y reglas

```
inyección de prompts
jailbreak
red teaming
mínimo privilegio
filtros
auditoría
AI Act
```


### Otro ejemplo

```
Lista de verificación antes de lanzar:
☐ ¿Datos personales protegidos y minimizados?
☐ ¿Filtros de entrada y salida activos?
☐ ¿Las herramientas tienen permisos mínimos?
☐ ¿Hay revisión humana en acciones críticas?
☐ ¿Se hizo red teaming?
☐ ¿El usuario sabe que habla con una IA?
```

### Ejercicios
1. ¿Qué es red teaming?
2. ¿Qué dato nunca se le da al modelo?
3. ¿Qué es defensa en capas?

<details><summary>Ver respuestas</summary>

1. Atacar el sistema a propósito para encontrar fallos
2. Secretos y credenciales
3. Varios controles combinados, no uno solo

</details>

### Pregunta de práctica
¿Qué es la inyección indirecta de prompts?
- A) Una prueba unitaria
- B) Un error de red
- C) Instrucciones maliciosas ocultas en documentos o páginas que el modelo lee
- D) Un tipo de embedding

<details><summary>Ver respuesta</summary>

**C**. El contenido externo manipula al modelo.

</details>
