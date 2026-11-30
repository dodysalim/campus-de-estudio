**Go · GO5**

# GO5.5 · Módulos, herramientas y CI para equipos

### Explicado fácil
Un equipo de Go comparte las mismas reglas: formato automático, análisis estático y compilación reproducible.

### Desarrollo
`go.mod`/`go.sum` fijan dependencias; `go mod tidy` las limpia; `go work` maneja varios módulos; versionado semántico. Herramientas: `gofmt`/`goimports`, `go vet`, `staticcheck`, `golangci-lint`, `govulncheck`, `go generate`, compilación cruzada con `GOOS`/`GOARCH`.

**Canal de CI típico:** lint → `go test -race` → build → escaneo de vulnerabilidades → imagen. Documenta con comentarios de paquete y `ExampleXxx` (ejemplos que también son pruebas).

#### 💬 Conversación de estudio: «Go en producción»

**Arquitecto Pablo:** En Go se prefieren interfaces pequeñas y paquetes cohesionados.

**Ingeniera Nadia:** ¿Y cómo mejoramos el rendimiento?

**Pablo:** Primero medimos con benchmarks y pprof; luego optimizamos. Las pruebas con tablas cubren muchos casos y el fuzzing busca entradas raras.

**Nadia:** ¿Y en operación?

**Pablo:** Logs estructurados, métricas, trazas, apagado ordenado y CI que ejecute pruebas y análisis en cada cambio.

### Fórmulas y reglas

```go
go.mod
go mod tidy
gofmt
go vet
golangci-lint
govulncheck
GOOS / GOARCH
ExampleXxx
```


### Otro ejemplo

```
Pipeline de CI recomendado:
1. gofmt -l . (debe estar vacío)
2. go vet ./...
3. golangci-lint run
4. go test -race -cover ./...
5. govulncheck ./...
6. GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go build -o app ./cmd/app
7. construir imagen y desplegar
```

### Ejercicios
1. ¿Qué archivo fija las dependencias?
2. ¿Cómo se compila para otro sistema?
3. ¿Qué hace go vet?

<details><summary>Ver respuestas</summary>

1. go.mod (con go.sum)
2. Con GOOS y GOARCH
3. Detecta construcciones sospechosas

</details>

### Pregunta de práctica
¿Qué herramienta busca vulnerabilidades conocidas?
- A) govulncheck
- B) gofmt
- C) go fix
- D) go doc

<details><summary>Ver respuesta</summary>

**A**. govulncheck.

</details>
