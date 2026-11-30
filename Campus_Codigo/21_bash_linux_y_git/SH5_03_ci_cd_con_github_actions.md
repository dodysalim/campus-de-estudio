**Bash, Linux y Git · SH5**

# SH5.3 · CI/CD con GitHub Actions

### Explicado fácil
Cada vez que subes código, un robot lo revisa, lo prueba, lo empaqueta y, si todo sale bien, lo despliega. Así los errores se detectan en minutos.

### Desarrollo
**CI**: compilar, analizar y probar en cada cambio. **CD**: publicar y desplegar. En GitHub Actions los flujos viven en `.github/workflows/*.yml`.

```yaml
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pip install -r requirements.txt
      - run: pytest
```

Usa *matrices* (varias versiones), caché, artefactos, **secretos** del repositorio y entornos con aprobación. Estrategias de despliegue: azul/verde y *canary*. Métricas DORA miden la salud de la entrega.

### Fórmulas y reglas

```bash
workflow YAML
on: push
jobs / steps
matrix
secrets
azul/verde
canary
DORA
```


### Otro ejemplo

```
name: CI
on: [push, pull_request]
jobs:
  prueba:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python: ["3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: ${{ matrix.python }} }
      - run: pip install -r requirements.txt
      - run: pytest -q
```

### Ejercicios
1. ¿Qué hace una matriz (matrix)?
2. ¿Qué es el despliegue canary?
3. ¿Qué mide DORA?

<details><summary>Ver respuestas</summary>

1. Ejecuta el mismo job con varias combinaciones
2. Liberar a un pequeño grupo antes que a todos
3. La eficacia de la entrega de software

</details>

### Pregunta de práctica
¿Dónde se guardan las contraseñas de un workflow?
- A) En Secrets
- B) En el YAML
- C) En el README
- D) En el commit

<details><summary>Ver respuesta</summary>

**A**. Secrets cifrados del repositorio.

</details>
