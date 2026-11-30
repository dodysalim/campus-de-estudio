// Java · JV1 · Bucles: for, while y do-while
//
// EXPLICADO FÁCIL:
// Un bucle repite una tarea: for cuando sabes cuántas veces, while mientras algo sea
// cierto y do-while cuando quieres hacerlo al menos una vez, como probar la sopa antes
// de decidir si necesita sal.
//
// FÓRMULAS / SINTAXIS:
//   for (int i = 0; i < n; i++)
//   while (c)
//   do { } while (c);
//   for (T x : lista)
//   break / continue

// dentro de main
for (int i = 1; i <= 5; i++) {
    System.out.print(i + " ");
}
System.out.println();
int suma = 0, n = 1;
while (n <= 5) {
    suma += n;
    n++;
}
System.out.println("Suma = " + suma);
int[] datos = {4, 8, 15};
for (int d : datos) {
    System.out.println(d * 2);
}

// --- RESULTADO ESPERADO ---
// 1 2 3 4 5
// Suma = 15
// 8
// 16
// 30
