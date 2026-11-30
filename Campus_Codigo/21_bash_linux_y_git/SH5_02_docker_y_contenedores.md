**Bash, Linux y Git · SH5**

# SH5.2 · Docker y contenedores

### Explicado fácil
Un contenedor es una caja sellada con tu programa y todo lo que necesita: funciona igual en tu computadora y en el servidor.

### Desarrollo
Una **imagen** es una plantilla de solo lectura; un **contenedor** es una instancia en ejecución.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
USER 1000
CMD ["python", "app.py"]
```

```bash
docker build -t miapp .
docker run -p 8080:80 -v datos:/data miapp
```

Buenas prácticas: compilaciones multietapa, imágenes mínimas, orden de capas para aprovechar la caché, `.dockerignore`, usuario no root y **sin secretos** dentro de la imagen.

### Fórmulas y reglas

```bash
Dockerfile
multietapa
docker run -p -v
compose
.dockerignore
USER no root
Trivy
```


### Otro ejemplo

```
# Dockerfile multietapa para una app Go
FROM golang:1.24 AS build
WORKDIR /src
COPY go.mod go.sum ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -o /app ./cmd/app

FROM gcr.io/distroless/static
COPY --from=build /app /app
USER nonroot
EXPOSE 8080
ENTRYPOINT ["/app"]
```

### Ejercicios
1. ¿Qué diferencia hay entre imagen y contenedor?
2. ¿Para qué sirve docker compose?
3. ¿Por qué usar USER no root?

<details><summary>Ver respuestas</summary>

1. La imagen es la plantilla; el contenedor es una instancia en ejecución
2. Para definir y levantar varios servicios juntos
3. Para reducir el riesgo si hay una intrusión

</details>

### Pregunta de práctica
¿Qué ventaja da una construcción multietapa?
- A) Evita usar caché
- B) Imagen final más pequeña y segura
- C) Solo sirve en Windows
- D) Más lenta

<details><summary>Ver respuesta</summary>

**B**. Solo se copia el resultado final.

</details>
