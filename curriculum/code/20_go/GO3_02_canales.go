// Go · GO3 · Canales
//
// EXPLICADO FÁCIL:
// Un canal es una tubería entre goroutines: una pone datos por un extremo y otra los
// recoge por el otro. En vez de compartir memoria, se comunican enviando mensajes.
//
// FÓRMULAS / SINTAXIS:
//   ch := make(chan int)
//   ch <- v
//   v := <-ch
//   close(ch)
//   for v := range ch
//   select

package main

import "fmt"

func productor(n int, ch chan<- int) {
	for i := 1; i <= n; i++ {
		ch <- i * i
	}
	close(ch)
}

func main() {
	ch := make(chan int)
	go productor(5, ch)
	for v := range ch {
		fmt.Println("recibido:", v)
	}
}

// --- RESULTADO ESPERADO ---
// recibido: 1
// recibido: 4
// recibido: 9
// recibido: 16
// recibido: 25
