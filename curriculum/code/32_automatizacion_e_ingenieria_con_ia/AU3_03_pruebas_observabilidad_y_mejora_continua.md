**Automatización e Ingeniería con IA · AU3**

# AU3.3 · Pruebas, observabilidad y mejora continua

### Explicado fácil
Cada respuesta de la IA es un experimento; necesitas registros y exámenes para mejorar sin romper lo que ya funciona.

### Desarrollo
Registra **trazas completas**: entrada, contexto recuperado, llamadas a herramientas, salida, costo, latencia, versión de prompt y de modelo, protegiendo los datos sensibles. Paneles con calidad, fallos de formato, tasa de rechazos y retroalimentación de usuarios; alertas de calidad. Los casos fallidos se convierten en **conjunto de evaluación** y las pruebas corren en CI antes de cada cambio.

### Fórmulas y reglas

```
trazas
paneles
feedback
casos fallidos → conjunto de evaluación
CI
alertas de calidad
```


### Otro ejemplo

```
Ciclo de mejora continua:
1. Usuario marca 👎 → se guarda la traza
2. Se etiqueta la causa (recuperación, prompt, herramienta)
3. Se añade a la batería de evaluación
4. Se corrige y se ejecuta toda la batería
5. Despliegue gradual con monitoreo
```

### Ejercicios
1. ¿Qué se registra en una traza?
2. ¿Qué se protege en los registros?
3. ¿Cómo se despliega un cambio?

<details><summary>Ver respuestas</summary>

1. Entrada, contexto, herramientas, salida, costo y versiones
2. Los datos sensibles
3. Gradualmente y con monitoreo

</details>

### Pregunta de práctica
¿A dónde van los casos fallidos reales?
- A) Al conjunto de evaluación
- B) A la papelera
- C) Al marketing
- D) A ninguna parte

<details><summary>Ver respuesta</summary>

**A**. Para no repetir el error.

</details>
