// Go · GO4 · Goroutines, canales y select
//
// EXPLICADO FÁCIL:
// Una goroutine es un trabajador ligero: puedes lanzar miles. Los canales son tubos
// por donde se pasan mensajes. El lema de Go: no te comuniques compartiendo memoria;
// comparte memoria comunicándote.
//
// FÓRMULAS / SINTAXIS:
//   go func()
//   chan
//   close
//   range
//   select
//   sync.WaitGroup
//   worker pool

package main

import (
	"fmt"
	"sync"
)

func trabajador(id int, tareas <-chan int, resultados chan<- int, wg *sync.WaitGroup) {
	defer wg.Done()
	for t := range tareas {
		resultados <- t * t
	}
}

func main() {
	tareas := make(chan int, 10)
	resultados := make(chan int, 10)
	var wg sync.WaitGroup
	for i := 0; i < 3; i++ {
		wg.Add(1)
		go trabajador(i, tareas, resultados, &wg)
	}
	for n := 1; n <= 5; n++ {
		tareas <- n
	}
	close(tareas)
	wg.Wait()
	close(resultados)
	suma := 0
	for r := range resultados {
		suma += r
	}
	fmt.Println("suma de cuadrados:", suma)
}

// --- RESULTADO ESPERADO ---
// suma de cuadrados: 55
