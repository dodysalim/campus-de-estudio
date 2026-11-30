**Reparación de Computadoras · PC3**

# PC3.3 · Recuperación de datos y clonado

### Explicado fácil
Cuando un disco falla, lo primero es no empeorarlo: dejar de usarlo y trabajar sobre una copia.

### Desarrollo
**Recuperar sin empeorar.**

1. **Deja de usar el disco**: cada escritura puede pisar lo que quieres recuperar.
2. **Clona** el disco sector por sector a otro y trabaja sobre la copia.
3. En un **archivo borrado**, un programa de recuperación puede hallarlo si no se sobrescribió (en SSD con TRIM, es mucho más difícil).
4. **Disco con clics o que no gira:** apágalo; solo un laboratorio especializado puede ayudar.
5. **Disco cifrado:** sin la clave de recuperación, no hay datos.
6. Verifica lo recuperado antes de entregarlo.

**Honestidad:** nunca prometas recuperar el 100 %.

**Cambio de HDD a SSD:** conecta el SSD con adaptador, clona con un programa fiable, apaga, cambia el disco y arranca.

#### 💬 Conversación de estudio: «Las fotos de la boda»

**Clienta Daniela:** Mi disco externo dejó de funcionar y tiene las fotos de mi boda. Hace «clic, clic».

**Técnico Ricardo:** Suéltalo, no lo conectes más. Cada vez que gira puede dañar más los platos.

**Daniela:** Pero ya lo probé varias veces, ¿no puedes arreglarlo tú?

**Ricardo:** No te voy a prometer nada. Con clics repetidos puede haber cabezales dañados y eso se trata en laboratorio con sala limpia, no con un destornillador en mi mesa. Abrirlo aquí lo empeoraría.

**Daniela:** ¿Y yo qué hago?

**Ricardo:** Llévalo a un laboratorio de recuperación, cuéntales el síntoma y pide un presupuesto. Y desde ahora, la regla 3-2-1: tus fotos en tres copias, en dos medios, una fuera de casa.

### Fórmulas y reglas

```
Dejar de usar → clonar → recuperar sobre la copia → verificar
```


### Otro ejemplo

```
Caso                       Qué hacer
-------------------------  -------------------------------------------------
Archivo borrado            Dejar de escribir en el disco; programa de recuperación
Disco con errores SMART    Clonar ya a otro disco; después reparar
Disco que hace clics       Apagar; laboratorio especializado
Cambio HDD → SSD           Clonar, verificar, cambiar y arrancar
Disco cifrado              Buscar la clave de recuperación primero
```

### Ejercicios
1. ¿Por qué se debe dejar de usar el disco?
2. ¿Qué se hace con un disco que hace clics?
3. ¿Se puede prometer recuperar todo?
4. ¿Qué necesitas si el disco está cifrado con BitLocker?

<details><summary>Ver respuestas</summary>

1. Para no sobrescribir los datos
2. Apagarlo y llevarlo a un laboratorio
3. No
4. La clave de recuperación

</details>

### Pregunta de práctica
Antes de intentar recuperar datos de un disco con fallas conviene…
- A) Hacer una imagen o clon y trabajar sobre la copia
- B) Seguir usándolo
- C) Formatearlo
- D) Golpearlo suavemente

<details><summary>Ver respuesta</summary>

**A**. Cada intento sobre el original puede empeorarlo.

</details>
