**Power BI · PB5**

# PB5.4 · Diseño de informes y narración con datos

### Explicado fácil
Un gran informe responde una pregunta en cinco segundos. Lo importante arriba a la izquierda, colores con propósito y cero adornos que no informen.

### Desarrollo
Principios: jerarquía visual, **un mensaje por página**, KPI arriba y detalle abajo, gráfico adecuado a la pregunta, contraste y **accesibilidad** (texto alternativo, orden de tabulación, paletas aptas para daltonismo). Un **tema JSON** aplica colores y fuentes corporativas de una sola vez. Cuenta una historia: contexto → hallazgo → acción recomendada, y usa *drill-through* y *tooltips* para explicar sin recargar la página.

### Fórmulas y reglas

```
jerarquía visual
KPI
drill-through
tooltips
tema JSON
accesibilidad
paleta daltónica
```


### Otro ejemplo

```
Plantilla de página:
┌──────────────────────────────┐
│ Título + filtros (segmentadores) │
├────────┬────────┬────────┤
│ KPI 1  │ KPI 2  │ KPI 3  │
├────────┴────────┴────────┤
│ Tendencia (líneas) │ Comparación (barras) │
├──────────────────────────────┤
│ Tabla de detalle / drill-through │
└──────────────────────────────┘
```

### Ejercicios
1. ¿Para qué sirve el drill-through?
2. ¿Cómo se unifica el estilo de la marca?
3. ¿Cuántos mensajes principales por página?

<details><summary>Ver respuestas</summary>

1. Ir a una página de detalle de un elemento seleccionado
2. Con un tema JSON
3. Uno

</details>

### Pregunta de práctica
¿Qué gráfico es mejor para una tendencia en el tiempo?
- A) Embudo
- B) Líneas
- C) Mapa de árbol
- D) Circular

<details><summary>Ver respuesta</summary>

**B**. Las líneas muestran evolución.

</details>
