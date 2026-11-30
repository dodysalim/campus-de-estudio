**Ciencia de Datos · 13**

# 13.12 · Power BI, modelo de datos y DAX

### Explicado fácil
Power BI conecta tus datos, los limpia y crea tableros interactivos que se actualizan solos. DAX es su calculadora: una medida como «Ventas totales» se recalcula automáticamente cuando filtras por mes o por ciudad.

### Explicación completa
Power BI conecta fuentes, transforma con Power Query, crea un modelo de datos con relaciones y construye dashboards interactivos. DAX es su lenguaje de fórmulas: columnas calculadas (fila a fila) y medidas (se calculan según los filtros).

### Fórmulas y reglas

- Ventas Totales = SUM(Ventas[Monto])
- Ventas LY = CALCULATE([Ventas Totales], SAMEPERIODLASTYEAR(Fecha[Fecha]))


### Ejemplo

```
Una medida Margen % = DIVIDE([Utilidad], [Ventas Totales]) se recalcula al filtrar por región o mes.
```

### Pregunta de práctica
En DAX, la función que modifica el contexto de filtro de un cálculo es:
- A) SUM
- B) CALCULATE
- C) RELATED
- D) FORMAT

<details><summary>Ver respuesta</summary>

**B**. CALCULATE es la función más importante de DAX.

</details>
