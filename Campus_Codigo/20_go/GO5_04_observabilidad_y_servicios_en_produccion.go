// Go · GO5 · Observabilidad y servicios en producción
//
// EXPLICADO FÁCIL:
// Un servicio en producción es como un avión: necesita instrumentos. Logs, métricas y
// trazas te dicen qué pasa sin tener que adivinar.
//
// FÓRMULAS / SINTAXIS:
//   slog
//   Prometheus
//   OpenTelemetry
//   /healthz
//   Shutdown
//   NotifyContext
//   timeouts
//   distroless

package main

import (
	"context"
	"log/slog"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"
)

func main() {
	log := slog.New(slog.NewJSONHandler(os.Stdout, nil))
	mux := http.NewServeMux()
	mux.HandleFunc("/healthz", func(w http.ResponseWriter, _ *http.Request) { w.Write([]byte("ok")) })
	srv := &http.Server{Addr: ":8080", Handler: mux, ReadTimeout: 5 * time.Second}
	ctx, stop := signal.NotifyContext(context.Background(), syscall.SIGTERM, os.Interrupt)
	defer stop()
	go srv.ListenAndServe()
	<-ctx.Done()
	log.Info("apagando")
	srv.Shutdown(context.Background())
}

// --- RESULTADO ESPERADO ---
// (se queda corriendo hasta recibir Ctrl+C; entonces imprime {"msg":"apagando"} y termina)
