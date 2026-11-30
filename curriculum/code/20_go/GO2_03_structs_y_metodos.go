// Go · GO2 · Structs y métodos
//
// EXPLICADO FÁCIL:
// Un struct es una ficha con campos. Los métodos son las acciones que esa ficha sabe
// hacer. Go no tiene clases, pero con structs y métodos logras lo mismo de forma más
// simple.
//
// FÓRMULAS / SINTAXIS:
//   type T struct { … }
//   func (t T) Metodo()
//   func (t *T) Modifica()
//   mayúscula = público

package main

import "fmt"

type Cuenta struct {
	Titular string
	Saldo   float64
}

func (c *Cuenta) Depositar(m float64) { c.Saldo += m }
func (c Cuenta) Resumen() string {
	return fmt.Sprintf("%s: $%.2f", c.Titular, c.Saldo)
}

func main() {
	c := Cuenta{Titular: "Ana", Saldo: 100}
	c.Depositar(50)
	fmt.Println(c.Resumen())
}

// --- RESULTADO ESPERADO ---
// Ana: $150.00
