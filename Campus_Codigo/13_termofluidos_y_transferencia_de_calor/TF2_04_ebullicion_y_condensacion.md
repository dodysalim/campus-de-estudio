**Termofluidos y Transferencia de Calor · TF2**

# TF2.4 · Ebullición y condensación

### Idea intuitiva
Cuando el agua hierve o el vapor se vuelve gotas, intercambian muchísimo calor con muy poca diferencia de temperatura: por eso las centrales y los refrigeradores los usan.

### Desarrollo
**Curva de ebullición.** Convección natural → **ebullición nucleada** (coeficientes muy altos) → **flujo crítico de calor** (CHF) → transición → **ebullición en película** (mala transferencia; hay que evitarla por riesgo de sobrecalentamiento y falla).

**Condensación.** En película (la gota fina fluye por la pared) o en gotas (más eficiente, difícil de mantener). Usos: calderas, evaporadores, condensadores, tubos de calor (*heat pipes*), enfriamiento electrónico por inmersión. Se diseña siempre por debajo del CHF con margen de seguridad.

**Ejemplo (agua, 1 atm).** Con exceso de temperatura de $5$–$30\,^\circ$C: ebullición nucleada, $h\approx10\,000$–$50\,000$ W/(m²K). Hacia $30\,^\circ$C: CHF $\approx1{,}1$ MW/m². Con más de $120\,^\circ$C: ebullición en película, $h$ bajo y peligro de quemado.

#### 💬 Conversación de estudio: «Convección y radiación»

**Profesor Pedro:** En convección forzada se calcula Nu con Re y Pr; la natural depende de la flotabilidad.

**Alumna Camila:** ¿Y la radiación?

**Pedro:** Sigue la ley de Stefan–Boltzmann: q = εσT⁴, con T en kelvin. Y la ebullición y la condensación mueven mucho calor con poca diferencia de temperatura.

### Resultados y fórmulas

- ebullición nucleada
- flujo crítico (CHF)
- película
- condensación en película / gotas
- tubo de calor


### Otro ejemplo

Curva de ebullición (agua, 1 atm):
ΔT_exceso ≈ 5 – 30 °C  → ebullición nucleada  h ≈ 10 000 – 50 000 W/m²K
ΔT_exceso ≈ 30 °C       → flujo crítico ≈ 1,1 MW/m²
ΔT_exceso > 120 °C      → ebullición en película h bajo (¡peligro de quemado!)

### Ejercicios propuestos
1. ¿Qué tipo de condensación es más eficiente?
2. ¿Qué es un tubo de calor?
3. ¿Por qué la ebullición nucleada es tan eficaz?

<details><summary>Ver respuestas</summary>

1. En gotas
2. Un dispositivo que transporta calor mediante evaporación y condensación
3. Por la agitación que producen las burbujas

</details>

### Problema de autoevaluación
¿Por qué debe evitarse operar sobre el flujo crítico de calor?
- A) Porque la transferencia cae y la superficie puede sobrecalentarse
- B) Porque se congela
- C) Porque aumenta la presión de vapor
- D) Porque no hay ebullición

<details><summary>Ver respuesta</summary>

**A**. Se forma una película de vapor aislante.

</details>
