**Ecuaciones Diferenciales · ED3**

# ED3.4 · Modelado con EDO: del problema real a la solución (visión senior)

### Idea intuitiva
El trabajo real no empieza con la ecuación, sino con una pregunta: ¿qué cambia, con qué rapidez y por qué? Modelar es traducir un fenómeno a matemáticas, resolver y volver a la realidad para validar.

### Desarrollo
**Proceso de modelado (visión profesional).**

1. Definir variables, unidades y supuestos.
2. Plantear balances (masa, energía, momentum, población).
3. Obtener la EDO y sus condiciones iniciales.
4. Adimensionalizar para ver qué parámetros importan.
5. Resolver (analítica o numéricamente).
6. Analizar estabilidad y sensibilidad.
7. Validar con datos y estimar parámetros (mínimos cuadrados).
8. Comunicar los límites del modelo.

**Industria.** Reactores y tanques, estructuras, farmacocinética, epidemiología, circuitos, vehículos. Herramientas: SymPy, SciPy, MATLAB/Simulink, Modelica.

**Ejemplo resuelto (tanque con calefactor).** Balance de energía $mc\dfrac{dT}{dt}=q-UA\,(T-T_{amb})$, lineal de primer orden con constante de tiempo $\tau=\dfrac{mc}{UA}$ y temperatura final $T_\infty=T_{amb}+\dfrac q{UA}$. Se mide $T(t)$ y se ajustan $\tau$ y $T_\infty$.

#### 💬 Conversación de estudio: «Cuando no hay fórmula»

**Doctor Pablo:** Si la EDO no se resuelve de forma exacta, ¿qué haces?

**Alumna Andrea:** Métodos numéricos: Euler da pasos pequeños y Runge–Kutta es más preciso.

**Pablo:** Y para el calor y la onda, ecuaciones en derivadas parciales: la del calor describe difusión; la de onda, vibraciones.

**Andrea:** Y modelar es traducir un problema real a una ecuación, resolverla, interpretar y validar.

### Resultados y fórmulas

$$\displaystyle \text{variables } \text{y } \text{supuestos } \to \text{balances } \to \mathrm{EDO} + \text{condiciones } \to \text{adimensionalizar } \to \text{resolver } \to \text{estabilidad } \to \text{validar con datos}$$


### Otro ejemplo

Ejemplo: tanque con calefactor
Balance de energía: m·c·dT/dt = q_calefactor − U·A·(T − T_amb)
→ dT/dt = (q − UA(T − T_amb))/(m c)   (lineal de 1.er orden)
Constante de tiempo τ = m c/(U A);

T_final = T_amb + q/(U A)
Validar: medir T(t) y ajustar $\tau$ y T_final.

### Ejercicios propuestos
1. ¿Qué es adimensionalizar?
2. ¿Qué herramienta ajusta parámetros a datos?
3. ¿Qué es la constante de tiempo del tanque?

<details><summary>Ver respuestas</summary>

1. Reescribir con variables sin unidades para ver los parámetros clave
2. Mínimos cuadrados
3. m c /(U A)

</details>

### Problema de autoevaluación
¿Qué se hace tras resolver el modelo?
- A) Cambiar las unidades
- B) Validarlo con datos y revisar sus límites
- C) Borrar los supuestos
- D) Olvidarlo

<details><summary>Ver respuesta</summary>

**B**. Un modelo útil es uno contrastado.

</details>
