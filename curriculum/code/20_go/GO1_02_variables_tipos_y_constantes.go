// Go · GO1 · Variables, tipos y constantes
//
// EXPLICADO FÁCIL:
// En Go declaras variables con var o con := (el atajo). El compilador adivina el tipo
// y no te deja usar una variable que no necesitas, para mantener el código limpio.
//
// FÓRMULAS / SINTAXIS:
//   var x int = 5
//   x := 5
//   const PI = 3.14
//   float64(x)
//   valor cero

nombre := "Ana"
var edad int = 28
altura := 1.65
activa := true
const Maximo = 100
var vacio int
fmt.Println(nombre, edad, altura, activa, Maximo, vacio)
fmt.Printf("%T %T %T\n", edad, altura, nombre)
fmt.Println(7/2, 7.0/2, float64(7)/2)

// --- RESULTADO ESPERADO ---
// Ana 28 1.65 true 100 0
// int float64 string
// 3 3.5 3.5
