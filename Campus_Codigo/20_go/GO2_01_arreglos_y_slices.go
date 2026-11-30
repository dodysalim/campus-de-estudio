// Go · GO2 · Arreglos y slices
//
// EXPLICADO FÁCIL:
// Un arreglo tiene tamaño fijo; un slice es una 'ventana' flexible sobre los datos que
// puede crecer con append. En la práctica casi siempre usas slices.
//
// FÓRMULAS / SINTAXIS:
//   s := []int{1,2,3}
//   append(s, x)
//   len(s)
//   cap(s)
//   s[a:b]
//   make([]int, n)
//   copy(dst, src)

nums := []int{5, 3, 8}
nums = append(nums, 1, 9)
fmt.Println(nums, len(nums))
fmt.Println(nums[1:4])
cuadrados := make([]int, 0, len(nums))
for _, n := range nums {
	cuadrados = append(cuadrados, n*n)
}
fmt.Println(cuadrados)

// --- RESULTADO ESPERADO ---
// [5 3 8 1 9] 5
// [3 8 1]
// [25 9 64 1 81]
