// Go · GO5 · Pruebas, tablas, benchmarks y fuzzing
//
// EXPLICADO FÁCIL:
// Go trae las pruebas incluidas: escribes un archivo _test.go y ejecutas go test. El
// estilo estrella son las pruebas por tabla: una lista de casos y un solo bucle.
//
// FÓRMULAS / SINTAXIS:
//   go test
//   TestXxx
//   tabla de casos
//   t.Run
//   -race
//   -bench
//   Fuzz
//   -cover

// archivo suma_test.go (se ejecuta con: go test ./...)
package main

import "testing"

func Suma(a, b int) int { return a + b }

func TestSuma(t *testing.T) {
	casos := []struct {
		nombre string
		a, b, quiero int
	}{
		{"positivos", 2, 3, 5},
		{"negativos", -1, -1, -2},
		{"cero", 0, 0, 0},
	}
	for _, c := range casos {
		t.Run(c.nombre, func(t *testing.T) {
			if got := Suma(c.a, c.b); got != c.quiero {
				t.Errorf("Suma(%d,%d)=%d, quiero %d", c.a, c.b, got, c.quiero)
			}
		})
	}
}

// --- RESULTADO ESPERADO ---
// --- PASS: TestSuma (0.00s)
//     --- PASS: TestSuma/positivos (0.00s)
//     --- PASS: TestSuma/negativos (0.00s)
//     --- PASS: TestSuma/cero (0.00s)
// PASS
