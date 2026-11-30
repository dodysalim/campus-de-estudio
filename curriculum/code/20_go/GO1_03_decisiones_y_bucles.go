// Go · GO1 · Decisiones y bucles
//
// EXPLICADO FÁCIL:
// Go tiene un solo bucle, for, que sirve para todo: contar, mientras y recorrer. Menos
// palabras que recordar.
//
// FÓRMULAS / SINTAXIS:
//   if cond { } else { }
//   switch { case x > 1: … }
//   for i := 0; i < n; i++
//   for cond { }
//   for i, v := range lista

nota := 15
if nota >= 18 {
	fmt.Println("Excelente")
} else if nota >= 14 {
	fmt.Println("Aprobado")
} else {
	fmt.Println("Reprobado")
}
suma := 0
for i := 1; i <= 5; i++ {
	suma += i
}
fmt.Println("Suma:", suma)
for i, fruta := range []string{"pera", "manzana", "uva"} {
	fmt.Println(i, fruta)
}

// --- RESULTADO ESPERADO ---
// Aprobado
// Suma: 15
// 0 pera
// 1 manzana
// 2 uva
