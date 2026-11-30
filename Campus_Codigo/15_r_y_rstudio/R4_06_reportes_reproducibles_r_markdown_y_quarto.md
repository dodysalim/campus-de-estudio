**R y RStudio · R4**

# R4.6 · Reportes reproducibles: R Markdown y Quarto

### Explicado fácil
R Markdown y Quarto mezclan texto, código y resultados en un solo documento. Si cambian los datos, aprietas un botón y todo el informe se actualiza solo.

### Desarrollo
**Documentos reproducibles.** Un `.Rmd` o `.qmd` tiene encabezado YAML, texto en Markdown y fragmentos de código (*chunks*) con opciones `echo`, `eval`, `warning`, `fig.cap`. Se renderiza a HTML, PDF, Word o diapositivas.

````
---
title: "Informe de ventas"
format: html
---
```{r}
summary(df)
```
````

Los **parámetros** generan el mismo informe para distintos casos. `Shiny` crea aplicaciones web interactivas y `renv` fija las versiones de los paquetes para reproducir el análisis.

#### 💬 Conversación de estudio: «R avanzado»

**Estadística Rosa:** Con tidyr dejo los datos en formato ordenado: una variable por columna.

**Colega Fabián:** ¿Y para contrastar hipótesis?

**Rosa:** t.test y cor.test; para modelos, lm y glm para regresión logística. Y con R Markdown o Quarto genero reportes reproducibles: código, resultados y texto juntos.

### Fórmulas y reglas

```r
YAML
chunks ```{r}
knitr
Quarto
params
Shiny
renv
```


### Otro ejemplo

```
---
title: "Informe de ventas"
format: html
params:
  anio: 2026
---

```{r}
#| echo: false
ventas |> dplyr::filter(anio == params$anio) |> dplyr::count(ciudad)
```
```

### Ejercicios
1. ¿Qué es un chunk?
2. ¿Para qué sirve Shiny?
3. ¿Qué formatos puede generar Quarto?

<details><summary>Ver respuestas</summary>

1. Un bloque de código dentro del documento
2. Para crear aplicaciones web interactivas en R
3. HTML, PDF, Word y presentaciones

</details>

### Pregunta de práctica
¿Qué paquete fija las versiones de las dependencias de un proyecto?
- A) renv
- B) knitr
- C) ggplot2
- D) dplyr

<details><summary>Ver respuesta</summary>

**A**. renv crea un entorno reproducible.

</details>
