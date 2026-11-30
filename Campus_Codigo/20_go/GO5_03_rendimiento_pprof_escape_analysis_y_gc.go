// Go · GO5 · Rendimiento: pprof, escape analysis y GC
//
// EXPLICADO FÁCIL:
// Go es rápido, pero se puede hacer lento sin querer. pprof es el cardiólogo: te
// muestra dónde gasta CPU y memoria el programa.
//
// FÓRMULAS / SINTAXIS:
//   pprof
//   go tool trace
//   escape analysis
//   sync.Pool
//   strings.Builder
//   GOGC
//   GOMEMLIMIT
//   benchstat

package main

import (
	"fmt"
	"strings"
)

func main() {
	var sb strings.Builder
	sb.Grow(64)
	for i := 0; i < 5; i++ {
		fmt.Fprintf(&sb, "%d,", i)
	}
	fmt.Println(sb.String())
	datos := make([]int, 0, 1000)
	for i := 0; i < 1000; i++ {
		datos = append(datos, i)
	}
	fmt.Println(len(datos), cap(datos))
}

// --- RESULTADO ESPERADO ---
// 0,1,2,3,4,
// 1000 1000
