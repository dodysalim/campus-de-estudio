// Go · GO1 · Funciones y retornos múltiples
//
// EXPLICADO FÁCIL:
// Las funciones de Go pueden devolver más de un resultado a la vez, como un cajero que
// te entrega el billete y el recibo en la misma operación. Es muy usado para devolver
// el resultado y un error.
//
// FÓRMULAS / SINTAXIS:
//   func f(a, b int) (int, error)
//   _ ignora
//   defer
//   closures

package main

import (
	"errors"
	"fmt"
)

func dividir(a, b float64) (float64, error) {
	if b == 0 {
		return 0, errors.New("división entre cero")
	}
	return a / b, nil
}

func contador() func() int {
	n := 0
	return func() int { n++; return n }
}

func main() {
	r, err := dividir(10, 4)
	fmt.Println(r, err)
	_, err = dividir(1, 0)
	fmt.Println(err)
	c := contador()
	c()
	fmt.Println(c())
	defer fmt.Println("fin")
	fmt.Println("trabajando")
}

// --- RESULTADO ESPERADO ---
// 2.5 <nil>
// división entre cero
// 2
// trabajando
// fin
