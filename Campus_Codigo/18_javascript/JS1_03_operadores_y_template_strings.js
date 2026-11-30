// JavaScript · JS1 · Operadores y template strings
//
// EXPLICADO FÁCIL:
// Los template strings son frases con huecos: escribes el texto entre acentos graves y
// metes los valores con ${ }. Así no armas el texto con muchos signos más.
//
// FÓRMULAS / SINTAXIS:
//   `texto ${var}`
//   a ** b
//   a ?? b
//   obj?.prop
//   valores falsy: 0, "", null, undefined, NaN, false

const nombre = "Luis";
const precio = 12.5;
const cantidad = 3;
console.log(`${nombre} compró ${cantidad} por $${(precio * cantidad).toFixed(2)}`);
console.log(17 % 5, 2 ** 10);
const usuario = { perfil: null };
console.log(usuario.perfil?.edad ?? "sin dato");
console.log(Boolean(0), Boolean("hola"));

// --- RESULTADO ESPERADO ---
// Luis compró 3 por $37.50
// 2 1024
// sin dato
// false true
