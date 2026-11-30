// Go · GO3 · Servidor web con net/http
//
// EXPLICADO FÁCIL:
// Con Go puedes crear un servidor web en pocas líneas, sin frameworks: es la razón de
// su fama en servicios y APIs.
//
// FÓRMULAS / SINTAXIS:
//   http.HandleFunc(ruta, fn)
//   http.ListenAndServe(":8080", nil)
//   json.NewEncoder(w).Encode(datos)

package main

import (
	"encoding/json"
	"net/http"
)

type Saludo struct {
	Mensaje string `json:"mensaje"`
}

func main() {
	http.HandleFunc("/hola", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(Saludo{Mensaje: "Hola desde Go"})
	})
	http.ListenAndServe(":8080", nil)
}

// --- RESULTADO ESPERADO ---
// Al visitar http://localhost:8080/hola se responde: {"mensaje":"Hola desde Go"}
