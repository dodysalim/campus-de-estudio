**C++ · CP5**

# CP5.5 · Diseño de software y estándares modernos

### Explicado fácil
Un senior de C++ no usa todas las funciones del lenguaje, sino las adecuadas: código simple, seguro y fácil de mantener.

### Desarrollo
**Diseño.** SOLID, composición sobre herencia, interfaces pequeñas, polimorfismo **estático** (plantillas, CRTP, concepts) frente al **dinámico** (`virtual`), `pimpl` para estabilidad binaria e inyección de dependencias.

**Estándares modernos (C++20/23).** Módulos, *coroutines*, *ranges*, `std::format`, `std::span`, `std::expected`, `std::print`.

**Interoperabilidad.** API de C estable (`extern "C"`), `pybind11` para Python, FFI. En proyectos de equipo: versionado semántico, integración continua y revisión de código.

#### 💬 Conversación de estudio: «C++ en producción»

**Arquitecto Gonzalo:** Dos hilos escriben la misma variable. ¿Qué pasa?

**Ingeniera Lucía:** Una condición de carrera. Se protege con un mutex o se usa std::atomic.

**Gonzalo:** ¿Y para rendimiento?

**Lucía:** Medir con un profiler, cuidar la localidad de caché y no optimizar a ciegas. Con CMake construyo el proyecto, con sanitizers detecto errores de memoria y con pruebas me protejo de regresiones.

### Fórmulas y reglas

```cpp
SOLID
CRTP
pimpl
módulos
coroutines
std::format
extern "C"
pybind11
semver
```


### Otro ejemplo

```
Checklist de revisión de código C++:
☐ ¿Algún new/delete o puntero crudo con dueño?
☐ ¿Parámetros grandes por const&, pequeños por valor?
☐ ¿Constructores explicit y miembros const donde corresponde?
☐ ¿Comprobación de límites y entradas?
☐ ¿Pruebas, sanitizers y clang-tidy limpios?
☐ ¿La interfaz pública es mínima y documentada?
```

### Ejercicios
1. ¿Para qué sirve pimpl?
2. ¿Qué aportan las coroutines?
3. ¿Qué es extern "C"?

<details><summary>Ver respuestas</summary>

1. Ocultar detalles de implementación y estabilizar el ABI
2. Programación asíncrona y generadores con sintaxis lineal
3. Una interfaz con enlace C estable

</details>

### Pregunta de práctica
¿Qué idioma usa polimorfismo estático?
- A) goto
- B) CRTP o plantillas
- C) macro
- D) virtual

<details><summary>Ver respuesta</summary>

**B**. Se resuelve en compilación.

</details>
