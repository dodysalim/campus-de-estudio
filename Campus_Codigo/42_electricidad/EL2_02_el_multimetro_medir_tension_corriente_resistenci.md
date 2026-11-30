**Electricidad · EL2**

# EL2.2 · El multímetro: medir tensión, corriente, resistencia y continuidad

### Explicado fácil
El multímetro es el termómetro del electricista: te dice qué le pasa al circuito sin adivinar.

### Desarrollo
**El multímetro.** Mide tensión, corriente, resistencia y continuidad. Elige CC (⎓) o CA (~) y un rango superior al valor esperado.

| Magnitud | Cómo se conecta |
|---|---|
| Tensión | En **paralelo** con el elemento |
| Corriente | En **serie** (abriendo el circuito) |
| Resistencia | Sin energía, componente aislado |
| Continuidad | Sin energía; pitido si hay camino |

La **pinza amperimétrica** mide la corriente abrazando *un solo* conductor, sin abrir el circuito. En tableros usa instrumentos de categoría **CAT III** o superior, y revisa que las puntas no estén dañadas.

**Error grave:** poner el multímetro en modo corriente y conectar las puntas en paralelo con una fuente. Es un cortocircuito (puede volar el fusible interno y herirte).

**Diagnóstico rápido en un tomacorriente de 120 V:** fase–neutro $\approx120\ \text{V}$; neutro–tierra $\approx0\ \text{V}$. Si neutro–tierra marca varias decenas de voltios, hay una falla en el neutro o en la tierra.

#### 💬 Conversación de estudio: «Medir antes de tocar»

**Iván** (estudiante): Mi hermano dice que para saber si hay luz basta tocar el cable con un dedo.

**Prof. Elena:** Eso es jugar a la ruleta. ¿Qué haríamos nosotros?

**Iván:** Cortar el breaker, ponerle mi candado y medir con el multímetro.

**Prof. Elena:** Medir *qué*, Iván. ¿Y cómo?

**Iván:** Tensión, en paralelo, entre fase y neutro, en CA.

**Prof. Elena:** Y antes de confiar en un «cero»…

**Iván:** Pruebo el multímetro en una fuente que sí tenga tensión, para saber que funciona. Luego mido, y vuelvo a probarlo.

**Prof. Elena:** Perfecto. Y si quiero saber cuánta corriente toma un motor sin abrir el circuito, ¿qué uso?

**Iván:** La pinza amperimétrica, abrazando un solo conductor.

**Prof. Elena:** Si abrazas fase y neutro juntos, la pinza lee casi cero, porque los campos se cancelan. Recuérdalo en tu práctica.

### Fórmulas y reglas

```
Tensión: en paralelo
Corriente: en serie
Resistencia: sin energía
Continuidad: sin energía
```


### Otro ejemplo

```
Lectura típica de un tomacorriente residencial de 120 V:
  fase–neutro:  ≈ 120 V CA
  neutro–tierra: ≈ 0 V (unos pocos voltios como máximo)
  fase–tierra:  ≈ 120 V CA
Si neutro–tierra marca decenas de voltios, hay una falla en el neutro o en la puesta a tierra.
```

### Ejercicios
1. ¿Cómo se mide la tensión?
2. ¿Se mide resistencia con el circuito energizado?
3. ¿Qué herramienta mide corriente sin abrir el circuito?
4. ¿Para qué sirve el modo continuidad?

<details><summary>Ver respuestas</summary>

1. En paralelo
2. No
3. Pinza amperimétrica
4. Para comprobar si hay un camino conductor

</details>

### Pregunta de práctica
Para medir la corriente de un circuito con un multímetro común, se conecta…
- A) En serie con la carga
- B) En paralelo con la fuente
- C) Sin cables
- D) Solo con la resistencia midiendo

<details><summary>Ver respuesta</summary>

**A**. El amperímetro debe ser atravesado por la corriente: en serie.

</details>
