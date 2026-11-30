**Matemáticas · 11**

# 11.4 · Métodos numéricos y análisis de errores

### Idea intuitiva
Cuando una ecuación no se puede resolver exacto, la computadora prueba y corrige, acercándose cada vez más, como jugar «frío o caliente» buscando un objeto escondido. Newton-Raphson se acerca muy rápido usando rectas tangentes.

### Desarrollo
**Métodos.** *Bisección:* se divide a la mitad un intervalo donde $f$ cambia de signo. *Newton–Raphson:* usa la tangente y converge rápido:

$$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)} .$$

**Errores.** *Redondeo* (precisión finita del computador) y *truncamiento* (cortar un proceso infinito).

**Ejemplo resuelto.** Para $\sqrt2$ se resuelve $x^2-2=0$ desde $x_0=1$: $x_1=1-\frac{-1}{2}=1{,}5$; $x_2=1{,}5-\frac{0{,}25}{3}\approx1{,}4167$ (el valor real es $1{,}4142\ldots$).

### Resultados y fórmulas

$$\displaystyle \text{Newton:}\ x_{n+1} = x_{n} - \frac{f(x_{n})}{f'(x_{n})}$$


### Otro ejemplo

Para $\sqrt{2}$ resolvemos x² − 2 = 0 desde x₀ = 1: x₁ = 1 − (−1)/2 = 1,5;

$$\displaystyle x_{2} = 1{,}5 - \frac{0{,}25}{3} \approx 1{,}4167$$

### Problema de autoevaluación
El método de bisección requiere que $f(a)$ y $f(b)$ tengan:
- A) El mismo signo
- B) Signos opuestos
- C) Valor cero
- D) Derivada cero

<details><summary>Ver respuesta</summary>

**B**. Así el teorema de Bolzano garantiza una raíz en medio.

</details>
