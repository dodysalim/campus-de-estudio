// Go · GO3 · Goroutines y WaitGroup
//
// EXPLICADO FÁCIL:
// Una goroutine es un trabajador liviano: lanzas miles sin problema. Es como contratar
// muchos ayudantes que hacen tareas a la vez mientras tú sigues con lo tuyo; WaitGroup
// es la lista de asistencia para esperar a que todos terminen.
//
// FÓRMULAS / SINTAXIS:
//   go f()
//   var wg sync.WaitGroup
//   wg.Add(1)
//   defer wg.Done()
//   wg.Wait()
//   sync.Mutex

package main

import (
	"fmt"
	"sync"
)

func main() {
	var wg sync.WaitGroup
	var mu sync.Mutex
	total := 0
	for i := 1; i <= 5; i++ {
		wg.Add(1)
		go func(n int) {
			defer wg.Done()
			mu.Lock()
			total += n
			mu.Unlock()
		}(i)
	}
	wg.Wait()
	fmt.Println("Suma:", total)
}

// --- RESULTADO ESPERADO ---
// Suma: 15
