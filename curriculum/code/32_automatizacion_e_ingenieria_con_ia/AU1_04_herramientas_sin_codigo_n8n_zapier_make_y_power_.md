**Automatización e Ingeniería con IA · AU1**

# AU1.4 · Herramientas sin código: n8n, Zapier, Make y Power Automate

### Explicado fácil
Piezas de LEGO para conectar aplicaciones: 'cuando llegue un correo con factura, guarda el PDF en Drive y anótalo en la hoja'.

### Desarrollo
Un flujo tiene un **disparador** (correo, formulario, horario, webhook) y **acciones** encadenadas con condiciones y bucles. Herramientas: n8n, Zapier, Make, Power Automate. Ventajas: rapidez, bajo costo inicial, accesible para no programadores. Límites: costo por ejecución, depuración y versionado más difíciles, dependencia del proveedor. Incluye siempre **manejo de errores** (¿qué pasa si falla un paso?) y notificación al responsable.

#### 💬 Conversación de estudio: «¿Vale la pena automatizar?»

**Gerente Carolina:** Mi equipo pasa 10 horas semanales copiando datos de correos a Excel.

**Analista Julián:** Primero medimos: 10 h × 4 semanas × 12 USD/h son 480 USD al mes. Si la automatización cuesta 600 USD y ahorra el 80 %, se paga en pocos meses.

**Carolina:** ¿Con qué la hago?

**Julián:** Si el equipo programa, Python con pandas y correo; si no, n8n, Zapier o Power Automate. Para conectar sistemas usamos APIs o webhooks, con JSON como formato.

**Carolina:** ¿Y si falla?

**Julián:** Registramos errores y avisamos; ninguna automatización queda sin supervisión.

### Fórmulas y reglas

```
disparador
acciones
condiciones
n8n / Zapier / Make / Power Automate
manejo de errores
```


### Otro ejemplo

```
Flujo: facturas por correo
Disparador: llega correo con adjunto PDF
→ extraer datos (IA / OCR)
→ validar total
→ si OK: guardar en Drive + registrar en Sheets
→ si falla: avisar por Slack a contabilidad
```

### Ejercicios
1. ¿Cuándo pasar de no-code a código?
2. ¿Qué debe tener todo flujo?
3. ¿Qué es n8n?

<details><summary>Ver respuestas</summary>

1. Cuando el flujo se vuelve complejo o crítico
2. Manejo de errores con notificación
3. Una herramienta de automatización de flujos

</details>

### Pregunta de práctica
¿Qué inicia un flujo automático?
- A) Una contraseña
- B) Un gráfico
- C) Un modelo
- D) Un disparador (trigger)

<details><summary>Ver respuesta</summary>

**D**. Un evento, un horario o un webhook.

</details>
