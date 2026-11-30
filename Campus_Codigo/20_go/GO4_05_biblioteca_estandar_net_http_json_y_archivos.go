// Go · GO4 · Biblioteca estándar: net/http, JSON y archivos
//
// EXPLICADO FÁCIL:
// Go trae casi todo para armar un servicio web sin dependencias externas: servidor
// HTTP, JSON, plantillas, archivos y pruebas.
//
// FÓRMULAS / SINTAXIS:
//   net/http
//   ServeMux
//   encoding/json
//   slog
//   httptest
//   io.Reader / io.Writer
//   flag

package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
)

type Usuario struct {
	ID     int    `json:"id"`
	Nombre string `json:"nombre"`
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /usuarios/{id}", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(Usuario{ID: 1, Nombre: "Ana"})
	})
	req := httptest.NewRequest("GET", "/usuarios/1", nil)
	rec := httptest.NewRecorder()
	mux.ServeHTTP(rec, req)
	fmt.Println(rec.Code, rec.Body.String())
}

// --- RESULTADO ESPERADO ---
// 200 {"id":1,"nombre":"Ana"}
