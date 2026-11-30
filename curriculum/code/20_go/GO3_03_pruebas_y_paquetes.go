// Go · GO3 · Pruebas y paquetes
//
// EXPLICADO FÁCIL:
// Go trae las pruebas incluidas, sin instalar nada: escribes una función de prueba y
// ejecutas go test. Los paquetes son las carpetas con las que organizas tu código.
//
// FÓRMULAS / SINTAXIS:
//   func TestX(t *testing.T)
//   go test
//   go test -cover
//   go mod init
//   t.Errorf
//   pruebas de tabla

// archivo suma_test.go
package main

import "testing"

func Suma(a, b int) int { return a + b }

func TestSuma(t *testing.T) {
	casos := []struct{ a, b, esperado int }{
		{1, 2, 3}, {0, 0, 0}, {-1, 1, 0},
	}
	for _, c := range casos {
		if r := Suma(c.a, c.b); r != c.esperado {
			t.Errorf("Suma(%d,%d)=%d, esperado %d", c.a, c.b, r, c.esperado)
		}
	}
}

// --- RESULTADO ESPERADO ---
// $ go test
// PASS
// ok  	ejemplo	0.002s
