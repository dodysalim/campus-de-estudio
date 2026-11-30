// Go · GO4 · Errores: wrap, errors.Is y errors.As
//
// EXPLICADO FÁCIL:
// En Go los errores son valores. Para saber qué pasó, los envuelves con contexto, como
// poner etiquetas en una caja: 'no se pudo abrir config: archivo no existe'.
//
// FÓRMULAS / SINTAXIS:
//   error
//   %w
//   errors.Is
//   errors.As
//   errors.Join
//   errores centinela
//   panic / recover

package main

import (
	"errors"
	"fmt"
)

var ErrNoExiste = errors.New("no existe")

type ErrValidacion struct{ Campo string }

func (e *ErrValidacion) Error() string { return "campo inválido: " + e.Campo }

func buscar(id int) error {
	if id == 0 {
		return &ErrValidacion{Campo: "id"}
	}
	return fmt.Errorf("usuario %d: %w", id, ErrNoExiste)
}

func main() {
	err := buscar(7)
	fmt.Println(err, errors.Is(err, ErrNoExiste))
	var v *ErrValidacion
	fmt.Println(errors.As(buscar(0), &v), v.Campo)
}

// --- RESULTADO ESPERADO ---
// usuario 7: no existe true
// true id
