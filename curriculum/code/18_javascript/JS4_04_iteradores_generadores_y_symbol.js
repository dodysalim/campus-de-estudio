// JavaScript · JS4 · Iteradores, generadores y Symbol
//
// EXPLICADO FÁCIL:
// Un generador es una máquina de caramelos que entrega uno cada vez que lo pides, sin
// fabricar todos de golpe. Sirve para listas enormes o infinitas.
//
// FÓRMULAS / SINTAXIS:
//   Symbol.iterator
//   function*
//   yield
//   for…of
//   for await
//   Map
//   Set
//   WeakMap

function* fibonacci() {
  let [a, b] = [0, 1];
  while (true) { yield a; [a, b] = [b, a + b]; }
}
const primeros = [];
for (const n of fibonacci()) { if (n > 50) break; primeros.push(n); }
console.log(primeros);
const m = new Map([["a", 1], ["b", 2]]);
console.log([...m.keys()], new Set([1, 2, 2, 3]).size);

// --- RESULTADO ESPERADO ---
// [
//   0, 1,  1,  2,  3,
//   5, 8, 13, 21, 34
// ]
// [ 'a', 'b' ] 3
