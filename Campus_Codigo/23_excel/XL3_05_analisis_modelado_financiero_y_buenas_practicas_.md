**Excel · XL3**

# XL3.5 · Análisis, modelado financiero y buenas prácticas de nivel senior

### Explicado fácil
Un analista senior no solo hace cálculos: construye modelos claros, auditables y a prueba de errores.

### Desarrollo
**Análisis:** *Buscar objetivo*, *Tabla de datos* (sensibilidad), *Administrador de escenarios*, **Solver** (optimización), regresión y hoja de previsión. **Financieras:** `VNA`, `TIR`, `PAGO`, `VF`, `VA`.

$$\text{VAN}=\sum_{t=0}^{n}\frac{F_t}{(1+r)^t}$$

**Buenas prácticas de modelado:** separar entradas, cálculos y resultados; no incrustar números en fórmulas («hardcodear»); nombrar rangos; documentar supuestos; auditar con *Rastrear precedentes* y revisar que los totales cuadren.

#### 💬 Conversación de estudio: «Excel avanzado»

**Analista Ricardo:** Con FILTRAR extraigo las filas que cumplen una condición y con UNICOS obtengo una lista sin repetidos. Se desbordan solas en las celdas vecinas.

**Jefa Lucía:** ¿Y cuando recibo datos desordenados cada semana?

**Ricardo:** Power Query: limpia, transforma y lo repites con un clic. Y para modelos grandes uso Power Pivot y medidas DAX.

**Lucía:** ¿Y los macros?

**Ricardo:** VBA o Office Scripts automatizan tareas repetitivas, pero hay que documentarlos y probarlos. Un buen modelo financiero separa supuestos, cálculos y resultados.

### Fórmulas y reglas

```
Solver
Buscar objetivo
tabla de datos
VNA/TIR/PAGO
auditoría de fórmulas
```


### Otro ejemplo

```
Modelo bien hecho:
• Hoja «Supuestos»: tasa, inflación, volumen (celdas azules)
• Hoja «Cálculos»: fórmulas coherentes, sin números pegados
• Hoja «Resultados»: tablero y gráficos
• Comprobación: balance cuadra = 0 (con SI para alertar)
• Sensibilidad: tabla de datos con ±10 % de la tasa
```

### Ejercicios
1. ¿Para qué sirve Buscar objetivo?
2. ¿Qué es Solver?
3. ¿Qué evita el uso de INDIRECTO?

<details><summary>Ver respuestas</summary>

1. Para hallar el valor de entrada que da un resultado deseado
2. Un complemento de optimización con restricciones
3. Recalcular de forma volátil y lenta

</details>

### Pregunta de práctica
Buena práctica de modelado es…
- A) Ocultar errores
- B) Escribir números dentro de fórmulas
- C) Separar supuestos, cálculos y resultados
- D) Combinar celdas

<details><summary>Ver respuesta</summary>

**C**. Claridad y auditabilidad.

</details>
