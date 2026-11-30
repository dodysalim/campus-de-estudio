// Go · GO4 · Genéricos en Go
//
// EXPLICADO FÁCIL:
// Los genéricos te dejan escribir una función una sola vez que sirve para varios
// tipos, como una caja que se adapta a lo que le metas.
//
// FÓRMULAS / SINTAXIS:
//   [T any]
//   comparable
//   constraints
//   slices.Sort
//   maps.Keys
//   ~int | ~float64

package main

import (
	"fmt"
	"slices"
)

type Numero interface{ ~int | ~float64 }

func Sumar[T Numero](xs []T) T {
	var s T
	for _, x := range xs {
		s += x
	}
	return s
}

func Mapear[T, U any](xs []T, f func(T) U) []U {
	r := make([]U, 0, len(xs))
	for _, x := range xs {
		r = append(r, f(x))
	}
	return r
}

func main() {
	fmt.Println(Sumar([]int{1, 2, 3}), Sumar([]float64{1.5, 2.5}))
	fmt.Println(Mapear([]int{1, 2, 3}, func(x int) string { return fmt.Sprint(x * x) }))
	n := []int{5, 2, 8}
	slices.Sort(n)
	fmt.Println(n, slices.Contains(n, 8))
}

// --- RESULTADO ESPERADO ---
// 6 4
// [1 4 9]
// [2 5 8] true
