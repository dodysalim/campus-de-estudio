**Automatización e Ingeniería con IA · AU3**

# AU3.4 · Seguridad, privacidad y cumplimiento en aplicaciones de IA

### Explicado fácil
Si el asistente puede leer toda la base de datos, un mensaje mal intencionado también podría hacerlo hablar.

### Desarrollo
Controles: **autorización a nivel de datos** (el modelo solo ve lo que el usuario puede ver), **minimización** y filtrado de datos personales antes de enviarlos a proveedores, contratos y regiones de datos, cifrado, límites de tasa, defensa contra **inyección de prompts**, políticas de retención y evaluación de impacto. Revisa con el área legal las obligaciones de protección de datos que apliquen.

#### 💬 Conversación de estudio: «Una aplicación con LLM en producción»

**Arquitecta Daniela:** Nuestro asistente responde bien pero cuesta caro y tarda 8 segundos.

**Ingeniero Sergio:** Revisemos costos y latencia: usamos un modelo pequeño para lo simple, recortamos el contexto y guardamos en caché las preguntas repetidas.

**Daniela:** ¿Y cómo sabemos que mejora?

**Sergio:** Con un conjunto de pruebas fijo y observabilidad: registramos entradas, salidas, tiempos y costos. Cada cambio se compara antes de publicarlo.

**Daniela:** ¿Y la privacidad?

**Sergio:** No enviamos datos personales innecesarios, controlamos accesos y nos protegemos de inyección de instrucciones.

### Fórmulas y reglas

```
autorización a nivel de datos
minimización
cifrado
inyección de prompts
retención
evaluación de impacto
```


### Otro ejemplo

```
Regla de oro: el modelo hereda los permisos del usuario, nunca más.
• Consulta SQL generada → ejecutarla con un usuario de solo lectura
• Sin acceso a tablas con datos personales innecesarios
• Confirmación humana antes de enviar correos o pagos
```

### Ejercicios
1. ¿Qué es minimización de datos?
2. ¿Cómo se limita una consulta SQL generada?
3. ¿Qué se confirma con un humano?

<details><summary>Ver respuestas</summary>

1. Enviar y guardar solo lo necesario
2. Con un usuario de solo lectura
3. Acciones sensibles como pagos o correos

</details>

### Pregunta de práctica
¿Qué permisos debe tener el modelo al consultar datos?
- A) Ninguno nunca
- B) Los mismos del usuario, no más
- C) Los del administrador
- D) Todos

<details><summary>Ver respuesta</summary>

**B**. Mínimo privilegio.

</details>
