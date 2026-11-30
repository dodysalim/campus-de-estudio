// JavaScript · JS1 · Bucles
//
// EXPLICADO FÁCIL:
// Un bucle repite una tarea: for cuando sabes cuántas veces, while mientras una
// condición sea cierta, for...of para pasear por cada elemento de una lista.
//
// FÓRMULAS / SINTAXIS:
//   for (let i = 0; i < n; i++)
//   for (const x of lista)
//   for (const k in obj)
//   while
//   break / continue

for (let i = 1; i <= 5; i++) {
  process.stdout.write(i + " ");
}
console.log();
let total = 0, n = 1;
while (n <= 5) { total += n; n++; }
console.log("Suma:", total);
for (const fruta of ["pera", "manzana", "uva"]) {
  console.log("Me gusta la", fruta);
}
const precios = { laptop: 800, mouse: 15 };
for (const clave in precios) console.log(clave, precios[clave]);

// --- RESULTADO ESPERADO ---
// 1 2 3 4 5
// Suma: 15
// Me gusta la pera
// Me gusta la manzana
// Me gusta la uva
// laptop 800
// mouse 15
