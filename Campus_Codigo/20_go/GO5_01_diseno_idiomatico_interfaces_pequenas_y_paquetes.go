// Go · GO5 · Diseño idiomático: interfaces pequeñas y paquetes
//
// EXPLICADO FÁCIL:
// En Go se prefiere lo simple: interfaces de uno o dos métodos, definidas donde se
// usan, y paquetes con un propósito claro.
//
// FÓRMULAS / SINTAXIS:
//   interfaces pequeñas
//   embedding
//   internal/
//   functional options
//   valor cero útil
//   cmd/

package main

import "fmt"

type Notificador interface{ Enviar(msg string) error }

type Correo struct{ Servidor string }

func (c Correo) Enviar(msg string) error { fmt.Println("correo vía", c.Servidor+":", msg); return nil }

type Servicio struct{ n Notificador }

type Opcion func(*Servicio)

func ConNotificador(n Notificador) Opcion { return func(s *Servicio) { s.n = n } }

func Nuevo(opts ...Opcion) *Servicio {
	s := &Servicio{n: Correo{Servidor: "smtp.local"}}
	for _, o := range opts {
		o(s)
	}
	return s
}

func main() {
	Nuevo().n.Enviar("hola")
}

// --- RESULTADO ESPERADO ---
// correo vía smtp.local: hola
