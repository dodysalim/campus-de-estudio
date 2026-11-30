// Go · GO2 · Mapas
//
// EXPLICADO FÁCIL:
// Un mapa es una agenda: buscas por una clave (el nombre) y obtienes el valor (el
// teléfono) muy rápido.
//
// FÓRMULAS / SINTAXIS:
//   m := map[string]int{}
//   m[k] = v
//   v, ok := m[k]
//   delete(m, k)
//   for k, v := range m

stock := map[string]int{"laptop": 5, "mouse": 20}
stock["silla"] = 8
stock["mouse"] -= 2
if n, ok := stock["mouse"]; ok {
	fmt.Println("mouse:", n)
}
_, existe := stock["mesa"]
fmt.Println(existe, len(stock))
delete(stock, "silla")
fmt.Println(stock)

// --- RESULTADO ESPERADO ---
// mouse: 18
// false 3
// map[laptop:5 mouse:18]
