// Go · GO1 · Qué es Go y tu primer programa
//
// EXPLICADO FÁCIL:
// Go (o Golang) lo creó Google para escribir programas rápidos y sencillos que
// atienden a millones de usuarios. Es como una navaja suiza pequeña: pocas piezas,
// todas útiles. Docker y Kubernetes están hechos con Go.
//
// FÓRMULAS / SINTAXIS:
//   package main
//   import "fmt"
//   func main() { … }
//   go run a.go
//   go build
//   gofmt

package main

import "fmt"

func main() {
	fmt.Println("Hola, mundo")
	fmt.Println("Aprendo Go")
}

// --- RESULTADO ESPERADO ---
// Hola, mundo
// Aprendo Go
