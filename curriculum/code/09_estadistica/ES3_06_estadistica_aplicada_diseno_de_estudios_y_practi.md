**Estadística · ES3**

# ES3.6 · Estadística aplicada: diseño de estudios y práctica profesional

### Idea intuitiva
Las mejores técnicas no arreglan un mal diseño: primero se planifica cómo se recogerán los datos, después se analizan y por último se comunica con honestidad.

### Desarrollo
**Diseño.** Pregunta clara, población, variables, muestreo, **tamaño de muestra y potencia**, aleatorización, controles y ciego. Estudios *experimentales* (permiten causalidad) vs *observacionales* (confusores, sesgos).

**Análisis.** Plan pre-especificado; supuestos revisados; corrección por comparaciones múltiples (Bonferroni, FDR); tamaños de efecto con intervalos; sensibilidad a atípicos y datos faltantes.

**Errores comunes.** *p-hacking*, confundir significancia con importancia, correlación $\ne$ causalidad, paradoja de Simpson, sobreajuste, extrapolar.

**Comunicación.** Gráficos honestos, lenguaje claro, reproducibilidad (código y datos) y ética. En producción se usa control estadístico de procesos (cartas de control, índices $C_p$ y $C_{pk}$).

#### 💬 Conversación de estudio: «Modelos estadísticos»

**Investigadora Carmen:** Quiero comparar el rendimiento de tres métodos de enseñanza. ¿Hago tres pruebas t?

**Asistente Hugo:** Mejor un ANOVA: compara varias medias a la vez y evita inflar el error. Si sale significativo, hago comparaciones múltiples para ver cuáles difieren.

**Carmen:** ¿Y si quiero relacionar horas de estudio con nota?

**Hugo:** Regresión lineal, y reviso los supuestos mirando los residuos. Para dos variables categóricas, chi-cuadrado.

**Carmen:** ¿Y si la muestra es pequeña o no es normal?

**Hugo:** Bootstrap o pruebas no paramétricas. Y con estadística bayesiana actualizo una creencia previa con los datos.

### Resultados y fórmulas

- plan pre-especificado
- potencia
- FDR
- tamaño de efecto
- Simpson
- cartas de control
$$\displaystyle \frac{Cp}{Cpk}$$


### Otro ejemplo

Lista de verificación de un estudio:
☐ Pregunta, hipótesis y métrica definidas ANTES de ver los datos
☐ Tamaño de muestra calculado (potencia ≥ 80 %)
☐ Aleatorización y control de confusores
☐ Supuestos del método revisados
☐ Resultados con intervalos y tamaño de efecto
☐ Código y datos reproducibles

### Ejercicios propuestos
1. ¿Qué corrige el FDR?
2. ¿Qué mide Cpk?
3. ¿Qué debe hacerse antes de ver los datos?

<details><summary>Ver respuestas</summary>

1. La proporción de falsos descubrimientos en comparaciones múltiples
2. La capacidad real de un proceso respecto a especificaciones
3. Definir hipótesis y plan de análisis

</details>

### Problema de autoevaluación
¿Qué es el p-hacking?
- A) Reducir n
- B) Probar muchos análisis hasta obtener p < 0,05
- C) Usar bayesiana
- D) Calcular p con software

<details><summary>Ver respuesta</summary>

**B**. Infla los falsos positivos.

</details>
