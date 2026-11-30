**Matemáticas · 11**

# 11.6 · Procesos estocásticos y cadenas de Markov

### Idea intuitiva
Una cadena de Markov es un sistema que salta entre estados y solo recuerda dónde está ahora, no cómo llegó. El clima de mañana depende del de hoy, no del de la semana pasada. Con suficientes saltos se llega a un equilibrio.

### Desarrollo
**Definición.** Una **cadena de Markov** pasa entre estados con probabilidades que dependen solo del estado actual. Se describe con una **matriz de transición** $P$ y su distribución evoluciona como $\pi_{n+1}=\pi_nP$. La **distribución estacionaria** cumple $\pi=\pi P$.

**Ejemplo resuelto.** Si hoy hay sol, mañana hay sol con $0{,}8$ y lluvia con $0{,}2$; si llueve, sol con $0{,}4$ y lluvia con $0{,}6$. En equilibrio, $0{,}2\,\pi_{\text{sol}}=0{,}4\,\pi_{\text{lluvia}}\Rightarrow\pi_{\text{sol}}=2\pi_{\text{lluvia}}$, y como suman $1$: $\pi_{\text{sol}}=\frac23$.

### Resultados y fórmulas

$$\displaystyle \pi _{n+1} = \pi _{n} \cdot P$$

$$\displaystyle \text{Estacionaria:}\ \pi = \pi \cdot P$$


### Otro ejemplo

Clima: si hoy hay sol, mañana hay sol con 0,8 y lluvia con 0,2;

si llueve, sol 0,4 y lluvia 0,6.

A largo plazo: 2/3 de días soleados.

### Problema de autoevaluación
La propiedad de Markov dice que el futuro depende:
- A) De todo el pasado
- B) Solo del estado actual
- C) Del estado inicial
- D) De nada

<details><summary>Ver respuesta</summary>

**B**. Es la propiedad de 'falta de memoria'.

</details>
