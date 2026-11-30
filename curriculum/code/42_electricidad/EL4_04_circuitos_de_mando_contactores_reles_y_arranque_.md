**Electricidad · EL4**

# EL4.4 · Circuitos de mando: contactores, relés y arranque directo

### Explicado fácil
Un contactor es un interruptor grande que se maneja con una señal pequeña: así un botón de 24 V comanda un motor de 20 HP.

### Desarrollo
**Potencia y mando.** El circuito de **potencia** lleva la energía al motor: breaker → contactor → relé térmico → motor. El circuito de **mando** (baja corriente) decide cuándo cierra el contactor.

Arranque con **sello**: el pulsador de **parada** es normalmente cerrado (NC) y va en serie; el de **marcha** es normalmente abierto (NO) y tiene en paralelo un contacto auxiliar NO del propio contactor. Al pulsar marcha, la bobina se energiza, el contactor cierra y su auxiliar mantiene la bobina aunque sueltes el botón. Si el térmico abre su contacto NC, todo se desenergiza.

El **enclavamiento** (interlock) evita cerrar dos contactores a la vez, por ejemplo en la inversión de giro: de lo contrario se produciría un cortocircuito entre fases.

#### 💬 Conversación de estudio: «El motor que zumba»

**Operario Tomás:** El motor de la bomba zumba pero no gira.

**Ing. Camila:** Apágalo ya. Un motor trifásico que zumba y no gira suele estar trabajando con una sola fase. ¿Qué viste en el tablero?

**Tomás:** El térmico saltó una vez y lo rearmé.

**Ing. Camila:** Cuidado, rearmar sin revisar es arriesgado. Con una fase abierta, los otros dos conductores toman más corriente y calientan el bobinado. Antes de medir, ¿qué hacemos?

**Tomás:** Bloqueo y etiqueto, y verifico que no haya tensión.

**Ing. Camila:** Bien. Luego medimos la tensión entre las tres fases con el motor desconectado, y revisamos fusibles y contactos del contactor.

**Tomás:** Encontré un fusible abierto en $L2$.

**Ing. Camila:** Esa era la causa. Cambia el fusible por otro **del mismo valor** y revisa el aislamiento del motor con el megóhmetro antes de volver a energizar. Si lo hubiera puenteado, la próxima vez quemaríamos el motor.

### Fórmulas y reglas

```
Marcha (NO) ∥ sello (NO del contactor) en serie con Parada (NC) y térmico (NC) → bobina
```


### Otro ejemplo

```
Esquema de mando (arranque con sello):

  L1 ──[Parada NC]──[Térmico NC]──┬──[Marcha NO]──┬──( Bobina K1 )── N
                                  └──[K1 NO]──────┘

Potencia: L1,L2,L3 → Q1 (breaker) → K1 (contactor) → F1 (térmico) → M (motor)
```

### Ejercicios
1. ¿Qué tipo de contacto tiene el botón de parada?
2. ¿Qué protege al motor de sobrecarga?
3. ¿Cómo se llama el diagrama que dibuja el mando en filas?
4. ¿Para qué sirve el enclavamiento entre dos contactores?

<details><summary>Ver respuestas</summary>

1. Normalmente cerrado
2. Relé térmico
3. Diagrama de escalera
4. Para evitar que se cierren a la vez

</details>

### Pregunta de práctica
El contacto que mantiene energizada la bobina después de soltar 'Marcha' se llama…
- A) Contacto de sello o enclavamiento
- B) Contacto de parada
- C) Fusible
- D) Neutro

<details><summary>Ver respuesta</summary>

**A**. Es un contacto auxiliar NO del contactor en paralelo con Marcha.

</details>
