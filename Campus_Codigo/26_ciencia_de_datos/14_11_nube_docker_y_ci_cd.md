**Ciencia de Datos · 14**

# 14.11 · Nube, Docker y CI/CD

### Explicado fácil
La nube es alquilar computadoras en vez de comprarlas. Docker empaqueta tu programa en un contenedor con todo lo que necesita, como una lonchera con la comida, los cubiertos y la servilleta: funciona igual en cualquier lugar. CI/CD prueba y publica automáticamente cada cambio.

### Explicación completa
La nube (AWS, Azure, Google Cloud) ofrece almacenamiento, cómputo y servicios de datos bajo demanda. Docker empaqueta una aplicación con todo lo que necesita en un contenedor que corre igual en cualquier máquina. CI/CD automatiza pruebas y despliegues en cada cambio de código.

### Fórmulas y reglas

$$\displaystyle \text{Dockerfile } \to \text{docker build } \to \text{docker run}$$


### Ejemplo

```
FROM python:3.12
COPY . /app
RUN pip install -r requirements.txt
CMD ["python", "pipeline.py"]
```

### Pregunta de práctica
¿Qué problema resuelve Docker?
- A) Diseñar bases de datos
- B) «En mi máquina sí funciona»: el entorno es el mismo en todas partes
- C) Crear gráficos
- D) Escribir SQL

<details><summary>Ver respuesta</summary>

**B**. Contenedores reproducibles.

</details>
