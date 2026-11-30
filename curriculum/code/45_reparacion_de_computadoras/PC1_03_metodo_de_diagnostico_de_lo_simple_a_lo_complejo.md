**Reparación de Computadoras · PC1**

# PC1.3 · Método de diagnóstico: de lo simple a lo complejo

### Explicado fácil
Un técnico no cambia piezas al azar: pregunta, observa, prueba y descarta, empezando por lo más barato y probable.

### Desarrollo
**Del síntoma a la causa.** Un buen técnico no «prueba piezas»: pregunta, observa y descarta.

1. **Escucha:** ¿qué pasó?, ¿cuándo empezó?, ¿hubo golpe, líquido o un cambio reciente?
2. **Lo evidente:** cable, regleta, interruptor de la fuente, cable de video.
3. **Observa:** luces, ruidos, olor a quemado.
4. **Configuración mínima:** CPU, una RAM, video integrado, sin periféricos. Añade de a una pieza.
5. **Pieza buena conocida:** sustituye para confirmar.
6. **Documenta.**

**POST:** al encender, la placa se autocomprueba y avisa con pitidos o luces. Los códigos dependen del fabricante: consulta el manual.

```
¿Enciende algo (luces, ventiladores)?
  No → cable, regleta, interruptor de la fuente, fuente, botón
  Sí → ¿hay imagen?
        No → cable de video, RAM, GPU, CPU
        Sí → ¿arranca el sistema?
              No → disco, sistema operativo, RAM
              Sí → rendimiento, drivers, virus, temperatura
```

#### 💬 Conversación de estudio: «No enciende»

**Clienta Marta:** Mi computadora ya no enciende. Ayer funcionaba.

**Técnico Óscar:** ¿Se apagó de golpe o se fue la luz?

**Marta:** Hubo un apagón y luego no encendió.

**Óscar:** Primero lo simple: ¿la regleta tiene luz? ¿El interruptor de atrás de la fuente está en I?

**Marta:** La regleta no tiene luz.

**Óscar:** Probablemente la regleta quedó dañada por el pico. Conecto la computadora directo a la pared… enciende. La computadora está bien; lo que falló fue la regleta.

**Marta:** ¡Qué alivio! ¿No necesito cambiar la fuente?

**Óscar:** No por ahora. Te recomiendo una regleta con protección o un UPS: un pico de tensión puede quemar la fuente la próxima vez.

### Fórmulas y reglas

```
Preguntar → revisar lo simple → configuración mínima → sustituir piezas conocidas → documentar
```


### Otro ejemplo

```
Árbol rápido:
¿Enciende algo (luces, ventiladores)?
  No → cable, regleta, interruptor de la fuente, fuente, botón
  Sí → ¿hay imagen?
       No → cable de video, RAM, tarjeta gráfica, CPU
       Sí → ¿arranca el sistema?
            No → disco, sistema operativo, RAM
            Sí → rendimiento, drivers, virus, temperatura
```

### Ejercicios
1. ¿Qué es el POST?
2. ¿Qué es una configuración mínima?
3. ¿Qué se hace antes de cambiar una pieza?
4. ¿Qué se documenta?

<details><summary>Ver respuestas</summary>

1. El autodiagnóstico de la placa al encender
2. Probar con las piezas esenciales
3. Descartar con una pieza buena conocida
4. Síntomas, pruebas y resultados

</details>

### Pregunta de práctica
El primer paso de un diagnóstico es…
- A) Formatear
- B) Escuchar al cliente y revisar lo evidente
- C) Comprar una fuente
- D) Cambiar la placa

<details><summary>Ver respuesta</summary>

**B**. Muchos problemas son cables sueltos o configuraciones.

</details>
