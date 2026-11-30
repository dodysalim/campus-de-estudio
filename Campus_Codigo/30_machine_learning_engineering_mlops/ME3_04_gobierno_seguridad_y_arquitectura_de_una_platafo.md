**Machine Learning Engineering (MLOps) · ME3**

# ME3.4 · Gobierno, seguridad y arquitectura de una plataforma de ML

### Explicado fácil
Cuando hay decenas de modelos, hace falta un reglamento: quién los crea, quién los aprueba y cómo se auditan.

### Desarrollo
**Gobierno:** inventario de modelos, fichas de modelo (*model cards*) y de datos, linaje, aprobaciones según el riesgo, auditoría y cumplimiento (protección de datos, regulación de IA). **Seguridad:** control de acceso por roles (RBAC), secretos en bóvedas, protección contra **envenenamiento de datos** y robo de modelos. **Arquitectura de plataforma:** datos → características → entrenamiento → registro → servicio → monitoreo. Operación: *runbooks* y *postmortems* sin culpables.

#### 💬 Conversación de estudio: «Cuando el mundo cambia»

**Arquitecta Paola:** Un modelo que hoy acierta puede fallar en seis meses. ¿Por qué?

**Ingeniero Camilo:** Por deriva de datos, si cambia la distribución de las entradas, o de concepto, si cambia la relación con el objetivo.

**Paola:** ¿Cómo lo detectamos?

**Camilo:** Monitoreando entradas y métricas. Un feature store comparte las mismas variables en entrenamiento y producción, y cuidamos costos, seguridad y gobierno.

### Fórmulas y reglas

```
model card
linaje
RBAC
secretos
envenenamiento de datos
plataforma
runbook
postmortem
```


### Otro ejemplo

```
Ficha de modelo (resumen):
• Propósito y usuarios · • Datos de entrenamiento y límites
• Métricas por grupo · • Riesgos y mitigaciones
• Dueño y contacto · • Fecha de reentrenamiento
• Plan de retiro
```

### Ejercicios
1. ¿Qué es el linaje de datos?
2. ¿Qué es el envenenamiento de datos?
3. ¿Qué ayuda a que los equipos no reinventen?

<details><summary>Ver respuestas</summary>

1. El rastro de dónde vienen y cómo se transforman los datos
2. Manipular datos de entrenamiento para dañar el modelo
3. Una plataforma con plantillas compartidas

</details>

### Pregunta de práctica
¿Qué es una ficha de modelo?
- A) Un documento que describe propósito, datos, métricas y límites
- B) Un tipo de gráfico
- C) Un archivo binario
- D) Una tabla SQL

<details><summary>Ver respuesta</summary>

**A**. Da transparencia y trazabilidad.

</details>
