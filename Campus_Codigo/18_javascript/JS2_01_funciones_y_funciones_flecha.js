// JavaScript · JS2 · Funciones y funciones flecha
//
// EXPLICADO FÁCIL:
// Una función es una receta con nombre. La función flecha es la versión corta, como
// escribir una nota rápida en lugar de una carta formal.
//
// FÓRMULAS / SINTAXIS:
//   function f(a) { return a }
//   const f = a => a
//   f(a = 0)
//   (...args)
//   callbacks

function area(base, altura = 1) {
  return base * altura;
}
const saludar = (nombre) => `Hola, ${nombre}`;
const sumar = (...nums) => nums.reduce((a, b) => a + b, 0);
console.log(area(4, 5), area(4));
console.log(saludar("Ana"));
console.log(sumar(1, 2, 3, 4));
const aplicar = (valor, fn) => fn(valor);
console.log(aplicar(5, x => x * x));

// --- RESULTADO ESPERADO ---
// 20 4
// Hola, Ana
// 10
// 25
