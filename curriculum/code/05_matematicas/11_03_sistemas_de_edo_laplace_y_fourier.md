**Matemáticas · 11**

# 11.3 · Sistemas de EDO, Laplace y Fourier

### Idea intuitiva
Fourier descubrió que cualquier sonido es una mezcla de ondas simples, como un jugo de frutas mezcladas que puedes separar en cada fruta. Así funcionan los ecualizadores y la compresión MP3. Laplace convierte problemas de cambio en álgebra más fácil.

### Desarrollo
**Ideas.** Un **sistema de EDO** modela varias variables que interactúan (depredador–presa). La **transformada de Laplace**

$$\begin{gathered}\mathcal L\{f(t)\}=\int_0^\infty e^{-st}f(t)\,dt \\ \mathcal L\{1\}=\frac1s,\qquad \mathcal L\{e^{at}\}=\frac1{s-a}\end{gathered}$$

convierte ecuaciones diferenciales en ecuaciones algebraicas (control, circuitos). Las **series de Fourier** descomponen una señal periódica en senos y cosenos; son la base del procesamiento de audio e imagen (MP3, JPEG).

**Ejemplo.** Un ecualizador de audio usa Fourier para separar graves (baja frecuencia) de agudos (alta).

### Resultados y fórmulas

- ℒ{f(t)} = ∫₀^∞ e^(−st)f(t)dt
- ℒ{1} = 1/s
- ℒ{e^(at)} = 1/(s − a)


### Otro ejemplo

Un ecualizador de audio usa Fourier para separar graves (baja frecuencia) de agudos (alta frecuencia).

### Problema de autoevaluación
La herramienta que descompone una señal periódica en senos y cosenos es:
- A) Transformada de Laplace
- B) Serie de Fourier
- C) Regla de Cramer
- D) Método de Newton

<details><summary>Ver respuesta</summary>

**B**. Fourier.

</details>
