**Matemáticas · 8**

# 8.12 · Pruebas de hipótesis y A/B testing

### Idea intuitiva
Una prueba de hipótesis es un juicio: se supone inocente (no hay efecto) hasta que la evidencia demuestre lo contrario. El p-valor dice qué tan sorprendentes serían los datos si fuera inocente; si es muy pequeño, se rechaza la inocencia.

### Desarrollo
**Método.** Se plantean $H_0$ (no hay efecto) y $H_1$ (sí lo hay). El **p-valor** es la probabilidad de observar datos tan extremos o más si $H_0$ fuera cierta. Si $p<\alpha$ (usualmente $0{,}05$), se rechaza $H_0$. *Error tipo I:* rechazar $H_0$ siendo cierta; *tipo II:* no rechazarla siendo falsa.

**Ejemplo resuelto (A/B).** Una web prueba dos botones: A convierte $5{,}0\%$ y B $5{,}8\%$, con $p=0{,}01<0{,}05$: la diferencia es estadísticamente significativa.

**Aviso.** Un $p$ pequeño no mide la *importancia* práctica del efecto, solo que es poco probable que sea azar.

### Resultados y fórmulas

$$\displaystyle \text{Rechazar } H_{0} \text{si } p - \text{valor } < \alpha$$
$$\displaystyle \text{Error tipo I:}\ \text{rechazar } H_{0} \text{siendo cierta}$$
- Error tipo II: no rechazarla siendo falsa


### Otro ejemplo

Una web prueba dos botones: A convierte 5,0% y B 5,8%, p = 0,01 < 0,05 ⇒ la diferencia es significativa.

### Problema de autoevaluación
Con α = 0,05 se obtiene p-valor = 0,20. ¿Qué se concluye?
- A) Se rechaza $H_{0}$
- B) No se rechaza $H_{0}$
- C) Se acepta $H_{1}$
- D) El test es inválido

<details><summary>Ver respuesta</summary>

**B**. 0,20 > 0,05: no hay evidencia suficiente.

</details>
