// Go · GO4 · context: cancelación y plazos
//
// EXPLICADO FÁCIL:
// Si un cliente se va, ¿para qué seguir cocinando su pedido? context avisa a todos los
// trabajadores que deben parar, o que se acabó el tiempo.
//
// FÓRMULAS / SINTAXIS:
//   context.WithCancel
//   WithTimeout
//   ctx.Done()
//   ctx.Err()
//   defer cancel()

package main

import (
	"context"
	"fmt"
	"time"
)

func lento(ctx context.Context) error {
	select {
	case <-time.After(500 * time.Millisecond):
		return nil
	case <-ctx.Done():
		return ctx.Err()
	}
}

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 50*time.Millisecond)
	defer cancel()
	fmt.Println(lento(ctx))
}

// --- RESULTADO ESPERADO ---
// context deadline exceeded
