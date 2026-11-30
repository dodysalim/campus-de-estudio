// JavaScript · JS2 · Arreglos y sus métodos: map, filter, reduce
//
// EXPLICADO FÁCIL:
// map es transformar toda la fruta en jugo; filter es quedarte solo con la fruta
// madura; reduce es juntar todo en un solo resultado, como sumar todo el dinero de la
// caja.
//
// FÓRMULAS / SINTAXIS:
//   arr.map(x => …)
//   arr.filter(x => …)
//   arr.reduce((acc, x) => …, inicial)
//   arr.find
//   [...a, ...b]
//   const [p, s] = arr

const nums = [1, 2, 3, 4, 5, 6];
const dobles = nums.map(n => n * 2);
const pares = nums.filter(n => n % 2 === 0);
const suma = nums.reduce((acc, n) => acc + n, 0);
console.log(dobles, pares, suma);
const frutas = ["pera", "manzana"];
frutas.push("uva");
console.log(frutas.includes("uva"), frutas.join(" - "));
const [primera, ...resto] = frutas;
console.log(primera, resto);
console.log(nums.find(n => n > 3));

// --- RESULTADO ESPERADO ---
// [ 2, 4, 6, 8, 10, 12 ] [ 2, 4, 6 ] 21
// true pera - manzana - uva
// pera [ 'manzana', 'uva' ]
// 4
