**Ciencia de Datos · 16**

# 16.6 · Pruebas de software y depuración

### Explicado fácil
Probar software es como revisar un auto: primero cada pieza por separado (pruebas unitarias), luego las piezas juntas (integración) y al final un recorrido completo (de extremo a extremo). Encontrar un error antes de entregar es mucho más barato que después.

### Explicación completa
Pirámide de pruebas: muchas unitarias (funciones), algunas de integración (componentes juntos) y pocas de sistema/extremo a extremo (todo el flujo). TDD: escribir la prueba antes del código. Depurar: reproducir el error, aislarlo, leer el traceback, corregir y agregar una prueba.


### Ejemplo

```
Antes de corregir un bug, escribe una prueba que falle por ese bug; así no vuelve a aparecer.
```

### Pregunta de práctica
En la pirámide de pruebas, ¿cuál debe haber en mayor cantidad?
- A) Extremo a extremo
- B) Unitarias
- C) Manuales
- D) De carga

<details><summary>Ver respuesta</summary>

**B**. Son rápidas y baratas.

</details>
