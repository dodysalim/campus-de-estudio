**Ciencia de Datos · 16**

# 16.10 · Escalabilidad, sistemas distribuidos y documentación

### Explicado fácil
Escalar es atender a más clientes. Vertical: un cocinero más rápido. Horizontal: más cocineros en paralelo. Un balanceador de carga es el anfitrión que reparte a los clientes entre las mesas. La documentación es el manual para que otros puedan mantener el sistema.

### Explicación completa
Escalar vertical: máquina más potente. Horizontal: más máquinas detrás de un balanceador de carga. Caché (Redis) para respuestas rápidas. Colas de mensajes para tareas asíncronas. La documentación técnica (README, docs de API, diagramas) permite mantener el sistema.


### Ejemplo

```
Una tienda en Black Friday agrega servidores automáticamente (autoescalado horizontal).
```

### Pregunta de práctica
Agregar más servidores para repartir la carga es escalar:
- A) Verticalmente
- B) Horizontalmente
- C) Diagonalmente
- D) Hacia abajo

<details><summary>Ver respuesta</summary>

**B**. Escalado horizontal.

</details>
