**Comunicación Profesional · CP2**

# CP2.5 · Comunicación técnica y de datos: documentar, reportar y explicar

### Explicado fácil
Cuando haces algo técnico, el trabajo no termina hasta que otra persona pueda entenderlo y repetirlo.

### Desarrollo
Para públicos no técnicos, **empieza por el problema de negocio y la conclusión**, no por la herramienta. Un reporte de datos responde: ¿qué pregunta tenía?, ¿qué datos usé y de dónde?, ¿qué encontré?, ¿qué tan confiable es? y ¿qué recomiendo? Un buen **README** explica: qué es el proyecto, cómo instalarlo y ejecutarlo, un ejemplo y sus límites. Traduce la jerga («tasa de error del 2 %» → «2 de cada 100 pedidos salen con falla»).

#### 💬 Conversación de estudio: «Un correo que se lee»

**Jefa Marta:** Tu correo de ayer tenía cinco párrafos y no entendí qué pedías.

**Analista Felipe:** Era para pedir una reunión.

**Marta:** Pon el asunto claro, la petición en la primera línea, los detalles después y una fecha límite. Un informe, igual: resumen, hallazgos y recomendación.

**Felipe:** ¿Y mi currículum?

**Marta:** Una página, logros medibles con verbos de acción y una carta de presentación personalizada para cada puesto.

### Fórmulas y reglas

```
problema → datos → hallazgo → confiabilidad → recomendación
README: qué, cómo, ejemplo, límites
```


### Otro ejemplo

```
README.md (esqueleto)
# Predicción de ventas
Qué hace: estima las ventas del próximo mes con regresión lineal.
Cómo usarlo:
    pip install -r requirements.txt
    python predecir.py datos/ventas.csv
Ejemplo de salida: «Ventas estimadas noviembre: 18 450 USD (±900)»
Limitaciones: no considera promociones.

COMMIT: «Corrige cálculo del IVA en reporte mensual»
BUG: Pasos: 1) abrir hoja Ventas 2) filtrar mes = marzo.
     Esperado: total 12 400. Obtenido: 11 980.
```

### Ejercicios
1. ¿Qué debe incluir un README?
2. ¿Cómo se redacta un buen commit?
3. ¿Por dónde se empieza ante un público no técnico?

<details><summary>Ver respuestas</summary>

1. Qué hace el proyecto, cómo instalarlo y ejecutarlo, ejemplos y límites
2. En imperativo, breve y específico
3. Por el problema de negocio y la conclusión

</details>

### Pregunta de práctica
¿Qué debe decir el título de un gráfico en un reporte?
- A) El nombre de la herramienta
- B) La conclusión principal
- C) Nada
- D) Solo el nombre de la variable

<details><summary>Ver respuesta</summary>

**B**. El título-conclusión guía al lector.

</details>
