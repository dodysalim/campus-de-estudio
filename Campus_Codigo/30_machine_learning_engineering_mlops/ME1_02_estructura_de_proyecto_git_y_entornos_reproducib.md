**Machine Learning Engineering (MLOps) · ME1**

# ME1.2 · Estructura de proyecto, Git y entornos reproducibles

### Explicado fácil
Una receta bien escrita que cualquiera puede repetir y obtener el mismo pastel: eso es reproducibilidad.

### Desarrollo
Estructura recomendada:

```
proyecto/
├── data/          # datos (no en Git: usar DVC)
├── notebooks/     # exploración
├── src/           # código importable
├── tests/
├── configs/
├── models/
└── pyproject.toml
```

**Git** para código; **DVC** o lakeFS para datos y modelos grandes. Entornos con versiones fijas (`uv`, `conda`, `venv`), contenedores **Docker**, semillas aleatorias fijas y `pre-commit` (formato y análisis automático). Objetivo: que otra persona reproduzca tus resultados con un solo comando.

### Fórmulas y reglas

```
src/
tests/
configs/
Git + DVC
uv/conda
Docker
semilla
pre-commit
```


### Otro ejemplo

```
proyecto/
├── data/ (versionado con DVC)
├── notebooks/ 01_eda.ipynb
├── src/
│   ├── features.py
│   ├── train.py
│   └── predict.py
├── tests/ test_features.py
├── configs/ train.yaml
├── Dockerfile
└── pyproject.toml
```

### Ejercicios
1. ¿Por qué fijar versiones de paquetes?
2. ¿Dónde va el código de producción?
3. ¿Para qué sirve la semilla aleatoria?

<details><summary>Ver respuestas</summary>

1. Para reproducir resultados
2. En módulos (src/), no en cuadernos
3. Para obtener los mismos resultados

</details>

### Pregunta de práctica
¿Para qué sirve DVC?
- A) Cifrar
- B) Compilar código
- C) Versionar datos y modelos grandes
- D) Dibujar gráficos

<details><summary>Ver respuesta</summary>

**C**. Git no maneja bien archivos grandes.

</details>
