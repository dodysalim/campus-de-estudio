**Ciencia de Datos · 16**

# 16.8 · Git colaborativo, CI/CD y DevOps

### Explicado fácil
Trabajar en equipo con Git es como escribir un libro entre varios: cada uno escribe su capítulo en una copia (rama) y luego alguien revisa antes de unirlo al libro principal (pull request). CI/CD es la imprenta automática que revisa y publica cada cambio.

### Explicación completa
Flujo colaborativo: rama por funcionalidad → pull request → revisión de código → merge. CI (integración continua): cada push ejecuta pruebas automáticas. CD (despliegue continuo): si pasan, se despliega solo. Herramientas: GitHub Actions, GitLab CI.


### Ejemplo

```
Un PR con tests en rojo no se fusiona hasta corregirlos.
```

### Pregunta de práctica
Ejecutar las pruebas automáticamente en cada cambio de código es:
- A) Integración continua
- B) Scrum
- C) Refactorización
- D) Normalización

<details><summary>Ver respuesta</summary>

**A**. Integración continua (CI): cada cambio dispara automáticamente la compilación y las pruebas, para detectar errores pronto.

</details>
