// Go · GO2 · Interfaces
//
// EXPLICADO FÁCIL:
// Una interfaz es una lista de habilidades. En Go no hace falta firmar nada: si tu
// tipo sabe hacer lo que la interfaz pide, ya la cumple automáticamente. 'Si camina
// como pato y suena como pato, es un pato'.
//
// FÓRMULAS / SINTAXIS:
//   type X interface { Metodo() T }
//   implementación implícita
//   any
//   type switch

package main

import (
	"fmt"
	"math"
)

type Figura interface {
	Area() float64
}
type Circulo struct{ R float64 }
type Rect struct{ B, H float64 }

func (c Circulo) Area() float64 { return math.Pi * c.R * c.R }
func (r Rect) Area() float64    { return r.B * r.H }

func main() {
	figuras := []Figura{Circulo{1}, Rect{3, 4}}
	for _, f := range figuras {
		fmt.Printf("%.2f\n", f.Area())
	}
}

// --- RESULTADO ESPERADO ---
// 3.14
// 12.00
