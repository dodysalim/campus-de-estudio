**Power BI · PB3**

# PB3.2 · Diseño de un buen informe

### Explicado fácil
Un informe se lee como un afiche: lo más importante arriba y a la izquierda, pocos colores, nada que sobre. Si necesitas explicar el gráfico, el gráfico no cumplió su trabajo.

### Desarrollo
Principios: (1) empieza con las **preguntas del usuario**; (2) KPI arriba (tarjetas); (3) filtros visibles; (4) detalle abajo; (5) **5–7 visuales** por página; (6) paleta de 2–4 colores, usando el color solo para resaltar; (7) **títulos que digan la conclusión** («Ventas crecieron 12 % en marzo» mejor que «Ventas por mes»); (8) alineación y espacios consistentes.

Extras: **formato condicional**, **tooltips** de página y **drill-through** para pasar de un resumen al detalle.

### Fórmulas y reglas

```
KPI arriba
filtros visibles
5 a 7 visuales
paleta limitada
títulos informativos
formato condicional
tooltips
drill-through
```


### Otro ejemplo

```
Estructura sugerida de una página:
┌──────────────────────────────────────┐
│ Título  |  Segmentaciones (año, ciudad)│
├───────┬───────┬───────┬──────────────┤
│ KPI 1 │ KPI 2 │ KPI 3 │ KPI 4        │
├───────┴───────┴──┬────┴──────────────┤
│ Tendencia mensual│ Top productos     │
├──────────────────┴───────────────────┤
│ Matriz de detalle                    │
└──────────────────────────────────────┘
```

### Ejercicios
1. ¿Cuántos colores se recomienda usar?
2. ¿Qué es drill-through?
3. ¿Qué es el formato condicional?

<details><summary>Ver respuestas</summary>

1. Pocos, de 2 a 4, y color solo para resaltar
2. Navegar a una página de detalle sobre un elemento seleccionado
3. Cambiar colores o íconos según el valor

</details>

### Pregunta de práctica
¿Dónde conviene ubicar los KPI principales?
- A) En otra página siempre
- B) Arriba, a la vista
- C) En el tooltip
- D) Al final

<details><summary>Ver respuesta</summary>

**B**. Lo más importante va arriba.

</details>
